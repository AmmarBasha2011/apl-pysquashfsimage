"""مولّد تلقائياً — مكتبة pysquashfsimage لـ APL.

مكتبة PySquashfsImage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية PySquashfsImage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSQUASHFSIMAGE_FUNCS = {
    "بي_سكواشفس_يماج_ستروكتور_دير_هيدير": "PySquashfsImage.structure.DirHeader",
    "بي_سكواشفس_يماج_ستروكتور_دير_ينتري": "PySquashfsImage.structure.DirEntry",
    "بي_سكواشفس_يماج_ستروكتور_سوبيربلوك": "PySquashfsImage.structure.Superblock",
    "بي_سكواشفس_يماج_ستروكتور_فراجمينت_ينتري": "PySquashfsImage.structure.FragmentEntry",
    "بي_سكواشفس_يماج_ستروكتور_كساتر_تابل": "PySquashfsImage.structure.XattrTable",
    "بي_سكواشفس_يماج_ستروكتور_كساتر_يد": "PySquashfsImage.structure.XattrId",
    "بي_سكواشفس_يماج_ستروكتور_ينود_FIFO_ينود": "PySquashfsImage.structure.inode.FIFOInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_بلوك_ديفيك_ينود": "PySquashfsImage.structure.inode.BlockDeviceInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_تشاراكتير_ديفيك_ينود": "PySquashfsImage.structure.inode.CharacterDeviceInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_ديريكتوري_ينود": "PySquashfsImage.structure.inode.DirectoryInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_ريجولار_ملف_ينود": "PySquashfsImage.structure.inode.RegularFileInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_سوكيت_ينود": "PySquashfsImage.structure.inode.SocketInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_سيملينك_ينود": "PySquashfsImage.structure.inode.SymlinkInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_FIFO_ينود": "PySquashfsImage.structure.inode.ExtendedFIFOInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_بلوك_ديفيك_ينود": "PySquashfsImage.structure.inode.ExtendedBlockDeviceInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_تشاراكتير_ديفيك_ينود": "PySquashfsImage.structure.inode.ExtendedCharacterDeviceInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_ديريكتوري_ينود": "PySquashfsImage.structure.inode.ExtendedDirectoryInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_ريجولار_ملف_ينود": "PySquashfsImage.structure.inode.ExtendedRegularFileInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_سوكيت_ينود": "PySquashfsImage.structure.inode.ExtendedSocketInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_سيملينك_ينود": "PySquashfsImage.structure.inode.ExtendedSymlinkInode",
    "بي_سكواشفس_يماج_ستروكتور_ينود_ينود_هيدير": "PySquashfsImage.structure.inode.InodeHeader",
    "بي_سكواشفس_يماج_سكواش_فس_يماج": "PySquashfsImage.SquashFsImage",
    "بي_سكواشفس_يماج_سكواش_فس_يماج_أغلق": "PySquashfsImage.SquashFsImage.close",
    "بي_سكواشفس_يماج_سكواش_فس_يماج_اقرأ_ملف": "PySquashfsImage.SquashFsImage.read_file",
    "بي_سكواشفس_يماج_سكواش_فس_يماج_تكرار_ملف": "PySquashfsImage.SquashFsImage.iter_file",
    "بي_سكواشفس_يماج_سكواش_فس_يماج_جد": "PySquashfsImage.SquashFsImage.find",
    "بي_سكواشفس_يماج_سكواش_فس_يماج_سيليكت": "PySquashfsImage.SquashFsImage.select",
    "بي_سكواشفس_يماج_سكواش_فس_يماج_فروم_بايتات": "PySquashfsImage.SquashFsImage.from_bytes",
    "بي_سكواشفس_يماج_سكواش_فس_يماج_فروم_ملف": "PySquashfsImage.SquashFsImage.from_file",
    "بي_سكواشفس_يماج_كساتر_اكتب_كساتر": "PySquashfsImage.xattr.write_xattr",
    "بي_سكواشفس_يماج_كساتر_يملك_كساترس": "PySquashfsImage.xattr.has_xattrs",
    "بي_سكواشفس_يماج_كومبريسور_LZO_كومبريسور": "PySquashfsImage.compressor.LZOCompressor",
    "بي_سكواشفس_يماج_كومبريسور_LZO_كومبريسور_ونكومبريس": "PySquashfsImage.compressor.LZOCompressor.uncompress",
    "بي_سكواشفس_يماج_كومبريسور_LZ_4_كومبريسور": "PySquashfsImage.compressor.LZ4Compressor",
    "بي_سكواشفس_يماج_كومبريسور_LZ_4_كومبريسور_ونكومبريس": "PySquashfsImage.compressor.LZ4Compressor.uncompress",
    "بي_سكواشفس_يماج_كومبريسور_XZ_كومبريسور": "PySquashfsImage.compressor.XZCompressor",
    "بي_سكواشفس_يماج_كومبريسور_XZ_كومبريسور_ونكومبريس": "PySquashfsImage.compressor.XZCompressor.uncompress",
    "بي_سكواشفس_يماج_كومبريسور_ZSTD_كومبريسور": "PySquashfsImage.compressor.ZSTDCompressor",
    "بي_سكواشفس_يماج_كومبريسور_ZSTD_كومبريسور_ونكومبريس": "PySquashfsImage.compressor.ZSTDCompressor.uncompress",
    "بي_سكواشفس_يماج_كومبريسور_زليب_كومبريسور": "PySquashfsImage.compressor.ZlibCompressor",
    "بي_سكواشفس_يماج_كومبريسور_زليب_كومبريسور_ونكومبريس": "PySquashfsImage.compressor.ZlibCompressor.uncompress",
    "بي_سكواشفس_يماج_كومبريسور_كومبريسور": "PySquashfsImage.compressor.Compressor",
    "بي_سكواشفس_يماج_كومبريسور_كومبريسور_ونكومبريس": "PySquashfsImage.compressor.Compressor.uncompress",
    "بي_سكواشفس_يماج_كونست_كومبريسيون": "PySquashfsImage.const.Compression",
    "بي_سكواشفس_يماج_كونست_نوع": "PySquashfsImage.const.Type",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_BIT": "PySquashfsImage.macro.SQUASHFS_BIT",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_CHECK_DATA": "PySquashfsImage.macro.SQUASHFS_CHECK_DATA",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BLOCK": "PySquashfsImage.macro.SQUASHFS_ID_BLOCK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BLOCK_BYTES": "PySquashfsImage.macro.SQUASHFS_ID_BLOCK_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BLOCK_وفسيت": "PySquashfsImage.macro.SQUASHFS_ID_BLOCK_OFFSET",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BYTES": "PySquashfsImage.macro.SQUASHFS_ID_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_بلوكس": "PySquashfsImage.macro.SQUASHFS_ID_BLOCKS",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_INODE_BLK": "PySquashfsImage.macro.SQUASHFS_INODE_BLK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_INODE_وفسيت": "PySquashfsImage.macro.SQUASHFS_INODE_OFFSET",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_MK_VFS_INODE": "PySquashfsImage.macro.SQUASHFS_MK_VFS_INODE",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_MODE": "PySquashfsImage.macro.SQUASHFS_MODE",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLK": "PySquashfsImage.macro.SQUASHFS_XATTR_BLK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLOCK": "PySquashfsImage.macro.SQUASHFS_XATTR_BLOCK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLOCK_BYTES": "PySquashfsImage.macro.SQUASHFS_XATTR_BLOCK_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLOCK_وفسيت": "PySquashfsImage.macro.SQUASHFS_XATTR_BLOCK_OFFSET",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BYTES": "PySquashfsImage.macro.SQUASHFS_XATTR_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_بلوكس": "PySquashfsImage.macro.SQUASHFS_XATTR_BLOCKS",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_وفسيت": "PySquashfsImage.macro.SQUASHFS_XATTR_OFFSET",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_BYTES": "PySquashfsImage.macro.SQUASHFS_FRAGMENT_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_INDEX": "PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEX",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_INDEX_BYTES": "PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEX_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_INDEX_وفسيت": "PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEX_OFFSET",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_ينديكسيس": "PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEXES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد": "PySquashfsImage.macro.SQUASHFS_COMPRESSED",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_BLOCK": "PySquashfsImage.macro.SQUASHFS_COMPRESSED_BLOCK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_SIZE": "PySquashfsImage.macro.SQUASHFS_COMPRESSED_SIZE",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_SIZE_BLOCK": "PySquashfsImage.macro.SQUASHFS_COMPRESSED_SIZE_BLOCK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BLOCK": "PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BLOCK_BYTES": "PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCK_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BLOCK_وفسيت": "PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCK_OFFSET",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BYTES": "PySquashfsImage.macro.SQUASHFS_LOOKUP_BYTES",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_بلوكس": "PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCKS",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_مكينود": "PySquashfsImage.macro.SQUASHFS_MKINODE",
    "بي_سكواشفس_يماج_ماكرو_لوكوب_INDEX": "PySquashfsImage.macro.LOOKUP_INDEX",
    "بي_سكواشفس_يماج_ماكرو_لوكوب_وفسيت": "PySquashfsImage.macro.LOOKUP_OFFSET",
    "بي_سكواشفس_يماج_ملف_FIFO": "PySquashfsImage.file.FIFO",
    "بي_سكواشفس_يماج_ملف_بلوك_ديفيك": "PySquashfsImage.file.BlockDevice",
    "بي_سكواشفس_يماج_ملف_تشاراكتير_ديفيك": "PySquashfsImage.file.CharacterDevice",
    "بي_سكواشفس_يماج_ملف_ديريكتوري": "PySquashfsImage.file.Directory",
    "بي_سكواشفس_يماج_ملف_ديريكتوري_جد": "PySquashfsImage.file.Directory.find",
    "بي_سكواشفس_يماج_ملف_ديريكتوري_ريتير": "PySquashfsImage.file.Directory.riter",
    "بي_سكواشفس_يماج_ملف_ديريكتوري_سيليكت": "PySquashfsImage.file.Directory.select",
    "بي_سكواشفس_يماج_ملف_ديريكتوري_يتيردير": "PySquashfsImage.file.Directory.iterdir",
    "بي_سكواشفس_يماج_ملف_ريجولار_ملف": "PySquashfsImage.file.RegularFile",
    "بي_سكواشفس_يماج_ملف_ريجولار_ملف_اقرأ_بايتات": "PySquashfsImage.file.RegularFile.read_bytes",
    "بي_سكواشفس_يماج_ملف_ريجولار_ملف_اقرأ_نص": "PySquashfsImage.file.RegularFile.read_text",
    "بي_سكواشفس_يماج_ملف_ريجولار_ملف_تكرار_بايتات": "PySquashfsImage.file.RegularFile.iter_bytes",
    "بي_سكواشفس_يماج_ملف_سوكيت": "PySquashfsImage.file.Socket",
    "بي_سكواشفس_يماج_ملف_سيملينك": "PySquashfsImage.file.Symlink",
    "بي_سكواشفس_يماج_ملف_سيملينك_ريدلينك": "PySquashfsImage.file.Symlink.readlink",
    "بي_سكواشفس_يماج_ملف_ملف": "PySquashfsImage.file.File",
    "بي_سكواشفس_يماج_وتيل_تشيك_سوبير": "PySquashfsImage.util.check_super",
    "بي_سكواشفس_يماج_وتيل_جد_سوبيربلوكس": "PySquashfsImage.util.find_superblocks",
    "بي_سكواشفس_يماج_يكستراكت_ابروبريات_وماسك": "PySquashfsImage.extract.appropriate_umask",
    "بي_سكواشفس_يماج_يكستراكت_اكتب_ملف": "PySquashfsImage.extract.write_file",
    "بي_سكواشفس_يماج_يكستراكت_ضبط_اتريبوتيس": "PySquashfsImage.extract.set_attributes",
    "بي_سكواشفس_يماج_يكستراكت_ونلينك": "PySquashfsImage.extract.unlink",
    "بي_سكواشفس_يماج_يكستراكت_يكستراكت_دير": "PySquashfsImage.extract.extract_dir",
    "بي_سكواشفس_يماج_يكستراكت_يكستراكت_ملف": "PySquashfsImage.extract.extract_file",
}

PYSQUASHFSIMAGE_CONSTS = {
    "بي_سكواشفس_يماج_ستروكتور_ينود_سكواشفس_ينفاليد_XATTR": "PySquashfsImage.structure.inode.SQUASHFS_INVALID_XATTR",
    "بي_سكواشفس_يماج_سكواشفس_ميتاداتا_SIZE": "PySquashfsImage.SQUASHFS_METADATA_SIZE",
    "بي_سكواشفس_يماج_سكواشفس_ينفاليد_BLK": "PySquashfsImage.SQUASHFS_INVALID_BLK",
    "بي_سكواشفس_يماج_سكواشفس_ينفاليد_FRAG": "PySquashfsImage.SQUASHFS_INVALID_FRAG",
    "بي_سكواشفس_يماج_كساتر_سكواشفس_ينفاليد_BLK": "PySquashfsImage.xattr.SQUASHFS_INVALID_BLK",
    "بي_سكواشفس_يماج_كساتر_سكواشفس_ينفاليد_XATTR": "PySquashfsImage.xattr.SQUASHFS_INVALID_XATTR",
    "بي_سكواشفس_يماج_كونست_DATA_بوفير_افتراضي": "PySquashfsImage.const.DATA_BUFFER_DEFAULT",
    "بي_سكواشفس_يماج_كونست_سكواشفس_CHECK": "PySquashfsImage.const.SQUASHFS_CHECK",
    "بي_سكواشفس_يماج_كونست_سكواشفس_GUIDS": "PySquashfsImage.const.SQUASHFS_GUIDS",
    "بي_سكواشفس_يماج_كونست_سكواشفس_MAGIC": "PySquashfsImage.const.SQUASHFS_MAGIC",
    "بي_سكواشفس_يماج_كونست_سكواشفس_MAJOR": "PySquashfsImage.const.SQUASHFS_MAJOR",
    "بي_سكواشفس_يماج_كونست_سكواشفس_MINOR": "PySquashfsImage.const.SQUASHFS_MINOR",
    "بي_سكواشفس_يماج_كونست_سكواشفس_NAME_LEN": "PySquashfsImage.const.SQUASHFS_NAME_LEN",
    "بي_سكواشفس_يماج_كونست_سكواشفس_START": "PySquashfsImage.const.SQUASHFS_START",
    "بي_سكواشفس_يماج_كونست_سكواشفس_UIDS": "PySquashfsImage.const.SQUASHFS_UIDS",
    "بي_سكواشفس_يماج_كونست_سكواشفس_USED_BLK": "PySquashfsImage.const.SQUASHFS_USED_BLK",
    "بي_سكواشفس_يماج_كونست_سكواشفس_كومبريسيد_BIT": "PySquashfsImage.const.SQUASHFS_COMPRESSED_BIT",
    "بي_سكواشفس_يماج_كونست_سكواشفس_كومبريسيد_BIT_BLOCK": "PySquashfsImage.const.SQUASHFS_COMPRESSED_BIT_BLOCK",
    "بي_سكواشفس_يماج_كونست_سكواشفس_ميتاداتا_LOG": "PySquashfsImage.const.SQUASHFS_METADATA_LOG",
    "بي_سكواشفس_يماج_كونست_سكواشفس_ميتاداتا_SIZE": "PySquashfsImage.const.SQUASHFS_METADATA_SIZE",
    "بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد": "PySquashfsImage.const.SQUASHFS_INVALID",
    "بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد_BLK": "PySquashfsImage.const.SQUASHFS_INVALID_BLK",
    "بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد_FRAG": "PySquashfsImage.const.SQUASHFS_INVALID_FRAG",
    "بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد_XATTR": "PySquashfsImage.const.SQUASHFS_INVALID_XATTR",
    "بي_سكواشفس_يماج_كونست_فراجمينت_بوفير_افتراضي": "PySquashfsImage.const.FRAGMENT_BUFFER_DEFAULT",
    "بي_سكواشفس_يماج_كونست_كومبريسيون_LZ4": "PySquashfsImage.const.Compression.LZ4",
    "بي_سكواشفس_يماج_كونست_كومبريسيون_LZMA": "PySquashfsImage.const.Compression.LZMA",
    "بي_سكواشفس_يماج_كونست_كومبريسيون_LZO": "PySquashfsImage.const.Compression.LZO",
    "بي_سكواشفس_يماج_كونست_كومبريسيون_NO": "PySquashfsImage.const.Compression.NO",
    "بي_سكواشفس_يماج_كونست_كومبريسيون_XZ": "PySquashfsImage.const.Compression.XZ",
    "بي_سكواشفس_يماج_كونست_كومبريسيون_ZLIB": "PySquashfsImage.const.Compression.ZLIB",
    "بي_سكواشفس_يماج_كونست_كومبريسيون_ZSTD": "PySquashfsImage.const.Compression.ZSTD",
    "بي_سكواشفس_يماج_كونست_نوع_DIR": "PySquashfsImage.const.Type.DIR",
    "بي_سكواشفس_يماج_كونست_نوع_FIFO": "PySquashfsImage.const.Type.FIFO",
    "بي_سكواشفس_يماج_كونست_نوع_FILE": "PySquashfsImage.const.Type.FILE",
    "بي_سكواشفس_يماج_كونست_نوع_LDIR": "PySquashfsImage.const.Type.LDIR",
    "بي_سكواشفس_يماج_كونست_نوع_LFIFO": "PySquashfsImage.const.Type.LFIFO",
    "بي_سكواشفس_يماج_كونست_نوع_LREG": "PySquashfsImage.const.Type.LREG",
    "بي_سكواشفس_يماج_كونست_نوع_بلكديف": "PySquashfsImage.const.Type.BLKDEV",
    "بي_سكواشفس_يماج_كونست_نوع_تشرديف": "PySquashfsImage.const.Type.CHRDEV",
    "بي_سكواشفس_يماج_كونست_نوع_سوكيت": "PySquashfsImage.const.Type.SOCKET",
    "بي_سكواشفس_يماج_كونست_نوع_سيملينك": "PySquashfsImage.const.Type.SYMLINK",
    "بي_سكواشفس_يماج_كونست_نوع_لبلكديف": "PySquashfsImage.const.Type.LBLKDEV",
    "بي_سكواشفس_يماج_كونست_نوع_لتشرديف": "PySquashfsImage.const.Type.LCHRDEV",
    "بي_سكواشفس_يماج_كونست_نوع_لسوكيت": "PySquashfsImage.const.Type.LSOCKET",
    "بي_سكواشفس_يماج_كونست_نوع_لسيملينك": "PySquashfsImage.const.Type.LSYMLINK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_CHECK": "PySquashfsImage.macro.SQUASHFS_CHECK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_BIT": "PySquashfsImage.macro.SQUASHFS_COMPRESSED_BIT",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_BIT_BLOCK": "PySquashfsImage.macro.SQUASHFS_COMPRESSED_BIT_BLOCK",
    "بي_سكواشفس_يماج_ماكرو_سكواشفس_ميتاداتا_SIZE": "PySquashfsImage.macro.SQUASHFS_METADATA_SIZE",
    "بي_سكواشفس_يماج_وتيل_MAGIC_BYTES": "PySquashfsImage.util.MAGIC_BYTES",
    "بي_سكواشفس_يماج_وتيل_سكواشفس_MAGIC": "PySquashfsImage.util.SQUASHFS_MAGIC",
    "بي_سكواشفس_يماج_يكستراكت_EPERM": "PySquashfsImage.extract.EPERM",
    "بي_سكواشفس_يماج_يكستراكت_S_IFBLK": "PySquashfsImage.extract.S_IFBLK",
    "بي_سكواشفس_يماج_يكستراكت_S_IFCHR": "PySquashfsImage.extract.S_IFCHR",
    "بي_سكواشفس_يماج_يكستراكت_S_IFIFO": "PySquashfsImage.extract.S_IFIFO",
    "بي_سكواشفس_يماج_يكستراكت_S_IWUSR": "PySquashfsImage.extract.S_IWUSR",
    "بي_سكواشفس_يماج_يكستراكت_S_يفسوك": "PySquashfsImage.extract.S_IFSOCK",
    "بي_سكواشفس_يماج_يكستراكت_يكسيست": "PySquashfsImage.extract.EEXIST",
    "بي_سكواشفس_يماج_يكستراكت_ينوينت": "PySquashfsImage.extract.ENOENT",
}

IMPORT_MODULES = ['PySquashfsImage', 'PySquashfsImage.compressor', 'PySquashfsImage.const', 'PySquashfsImage.extract', 'PySquashfsImage.file', 'PySquashfsImage.macro', 'PySquashfsImage.structure', 'PySquashfsImage.structure.inode', 'PySquashfsImage.util', 'PySquashfsImage.xattr']
IMPORT_CHECK = r"(?<![\w.])(?:PySquashfsImage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSQUASHFSIMAGE_HELP = [
    "# pysquashfsimage - مكتبة PySquashfsImage للغة APL",
]

_PYSQUASHFSIMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysquashfsimage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSQUASHFSIMAGE_CONSTS:
        return PYSQUASHFSIMAGE_CONSTS[word]
    if word in PYSQUASHFSIMAGE_FUNCS:
        return PYSQUASHFSIMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSQUASHFSIMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSQUASHFSIMAGE_TOKEN.sub(_pysquashfsimage_replace, text)
