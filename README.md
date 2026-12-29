Last updated: 2026-12-06

# مكتبة pysquashfsimage للغة APL

مكتبة PySquashfsImage للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `PySquashfsImage`.

## التثبيت

```
عمار مكتبة تحميل pysquashfsimage
```

أو من داخل مشروعك:

```apl
استورد PySquashfsImage
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `PySquashfsImage`، فلازم تكون متسطبة:

```
pip install PySquashfsImage
```

## الكلمات اللي بتضيفها

**164 عنصراً عربياً** (الدوال: 104، الثوابت: 60).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_سكواشفس_يماج_ستروكتور_دير_هيدير` | `PySquashfsImage.structure.DirHeader` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_دير_ينتري` | `PySquashfsImage.structure.DirEntry` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_سوبيربلوك` | `PySquashfsImage.structure.Superblock` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_فراجمينت_ينتري` | `PySquashfsImage.structure.FragmentEntry` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_كساتر_تابل` | `PySquashfsImage.structure.XattrTable` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_كساتر_يد` | `PySquashfsImage.structure.XattrId` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_FIFO_ينود` | `PySquashfsImage.structure.inode.FIFOInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_بلوك_ديفيك_ينود` | `PySquashfsImage.structure.inode.BlockDeviceInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_تشاراكتير_ديفيك_ينود` | `PySquashfsImage.structure.inode.CharacterDeviceInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_ديريكتوري_ينود` | `PySquashfsImage.structure.inode.DirectoryInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_ريجولار_ملف_ينود` | `PySquashfsImage.structure.inode.RegularFileInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_سوكيت_ينود` | `PySquashfsImage.structure.inode.SocketInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_سيملينك_ينود` | `PySquashfsImage.structure.inode.SymlinkInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_FIFO_ينود` | `PySquashfsImage.structure.inode.ExtendedFIFOInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_بلوك_ديفيك_ينود` | `PySquashfsImage.structure.inode.ExtendedBlockDeviceInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_تشاراكتير_ديفيك_ينود` | `PySquashfsImage.structure.inode.ExtendedCharacterDeviceInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_ديريكتوري_ينود` | `PySquashfsImage.structure.inode.ExtendedDirectoryInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_ريجولار_ملف_ينود` | `PySquashfsImage.structure.inode.ExtendedRegularFileInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_سوكيت_ينود` | `PySquashfsImage.structure.inode.ExtendedSocketInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_يكستينديد_سيملينك_ينود` | `PySquashfsImage.structure.inode.ExtendedSymlinkInode` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_ينود_هيدير` | `PySquashfsImage.structure.inode.InodeHeader` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج` | `PySquashfsImage.SquashFsImage` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج_أغلق` | `PySquashfsImage.SquashFsImage.close` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج_اقرأ_ملف` | `PySquashfsImage.SquashFsImage.read_file` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج_تكرار_ملف` | `PySquashfsImage.SquashFsImage.iter_file` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج_جد` | `PySquashfsImage.SquashFsImage.find` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج_سيليكت` | `PySquashfsImage.SquashFsImage.select` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج_فروم_بايتات` | `PySquashfsImage.SquashFsImage.from_bytes` | دالة |
| `بي_سكواشفس_يماج_سكواش_فس_يماج_فروم_ملف` | `PySquashfsImage.SquashFsImage.from_file` | دالة |
| `بي_سكواشفس_يماج_كساتر_اكتب_كساتر` | `PySquashfsImage.xattr.write_xattr` | دالة |
| `بي_سكواشفس_يماج_كساتر_يملك_كساترس` | `PySquashfsImage.xattr.has_xattrs` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_LZO_كومبريسور` | `PySquashfsImage.compressor.LZOCompressor` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_LZO_كومبريسور_ونكومبريس` | `PySquashfsImage.compressor.LZOCompressor.uncompress` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_LZ_4_كومبريسور` | `PySquashfsImage.compressor.LZ4Compressor` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_LZ_4_كومبريسور_ونكومبريس` | `PySquashfsImage.compressor.LZ4Compressor.uncompress` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_XZ_كومبريسور` | `PySquashfsImage.compressor.XZCompressor` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_XZ_كومبريسور_ونكومبريس` | `PySquashfsImage.compressor.XZCompressor.uncompress` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_ZSTD_كومبريسور` | `PySquashfsImage.compressor.ZSTDCompressor` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_ZSTD_كومبريسور_ونكومبريس` | `PySquashfsImage.compressor.ZSTDCompressor.uncompress` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_زليب_كومبريسور` | `PySquashfsImage.compressor.ZlibCompressor` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_زليب_كومبريسور_ونكومبريس` | `PySquashfsImage.compressor.ZlibCompressor.uncompress` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_كومبريسور` | `PySquashfsImage.compressor.Compressor` | دالة |
| `بي_سكواشفس_يماج_كومبريسور_كومبريسور_ونكومبريس` | `PySquashfsImage.compressor.Compressor.uncompress` | دالة |
| `بي_سكواشفس_يماج_كونست_كومبريسيون` | `PySquashfsImage.const.Compression` | دالة |
| `بي_سكواشفس_يماج_كونست_نوع` | `PySquashfsImage.const.Type` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_BIT` | `PySquashfsImage.macro.SQUASHFS_BIT` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_CHECK_DATA` | `PySquashfsImage.macro.SQUASHFS_CHECK_DATA` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BLOCK` | `PySquashfsImage.macro.SQUASHFS_ID_BLOCK` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BLOCK_BYTES` | `PySquashfsImage.macro.SQUASHFS_ID_BLOCK_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BLOCK_وفسيت` | `PySquashfsImage.macro.SQUASHFS_ID_BLOCK_OFFSET` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_BYTES` | `PySquashfsImage.macro.SQUASHFS_ID_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_ID_بلوكس` | `PySquashfsImage.macro.SQUASHFS_ID_BLOCKS` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_INODE_BLK` | `PySquashfsImage.macro.SQUASHFS_INODE_BLK` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_INODE_وفسيت` | `PySquashfsImage.macro.SQUASHFS_INODE_OFFSET` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_MK_VFS_INODE` | `PySquashfsImage.macro.SQUASHFS_MK_VFS_INODE` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_MODE` | `PySquashfsImage.macro.SQUASHFS_MODE` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLK` | `PySquashfsImage.macro.SQUASHFS_XATTR_BLK` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLOCK` | `PySquashfsImage.macro.SQUASHFS_XATTR_BLOCK` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLOCK_BYTES` | `PySquashfsImage.macro.SQUASHFS_XATTR_BLOCK_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BLOCK_وفسيت` | `PySquashfsImage.macro.SQUASHFS_XATTR_BLOCK_OFFSET` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_BYTES` | `PySquashfsImage.macro.SQUASHFS_XATTR_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_بلوكس` | `PySquashfsImage.macro.SQUASHFS_XATTR_BLOCKS` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_XATTR_وفسيت` | `PySquashfsImage.macro.SQUASHFS_XATTR_OFFSET` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_BYTES` | `PySquashfsImage.macro.SQUASHFS_FRAGMENT_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_INDEX` | `PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEX` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_INDEX_BYTES` | `PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEX_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_INDEX_وفسيت` | `PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEX_OFFSET` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_فراجمينت_ينديكسيس` | `PySquashfsImage.macro.SQUASHFS_FRAGMENT_INDEXES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد` | `PySquashfsImage.macro.SQUASHFS_COMPRESSED` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_BLOCK` | `PySquashfsImage.macro.SQUASHFS_COMPRESSED_BLOCK` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_SIZE` | `PySquashfsImage.macro.SQUASHFS_COMPRESSED_SIZE` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_SIZE_BLOCK` | `PySquashfsImage.macro.SQUASHFS_COMPRESSED_SIZE_BLOCK` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BLOCK` | `PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCK` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BLOCK_BYTES` | `PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCK_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BLOCK_وفسيت` | `PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCK_OFFSET` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_BYTES` | `PySquashfsImage.macro.SQUASHFS_LOOKUP_BYTES` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_لوكوب_بلوكس` | `PySquashfsImage.macro.SQUASHFS_LOOKUP_BLOCKS` | دالة |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_مكينود` | `PySquashfsImage.macro.SQUASHFS_MKINODE` | دالة |
| `بي_سكواشفس_يماج_ماكرو_لوكوب_INDEX` | `PySquashfsImage.macro.LOOKUP_INDEX` | دالة |
| `بي_سكواشفس_يماج_ماكرو_لوكوب_وفسيت` | `PySquashfsImage.macro.LOOKUP_OFFSET` | دالة |
| `بي_سكواشفس_يماج_ملف_FIFO` | `PySquashfsImage.file.FIFO` | دالة |
| `بي_سكواشفس_يماج_ملف_بلوك_ديفيك` | `PySquashfsImage.file.BlockDevice` | دالة |
| `بي_سكواشفس_يماج_ملف_تشاراكتير_ديفيك` | `PySquashfsImage.file.CharacterDevice` | دالة |
| `بي_سكواشفس_يماج_ملف_ديريكتوري` | `PySquashfsImage.file.Directory` | دالة |
| `بي_سكواشفس_يماج_ملف_ديريكتوري_جد` | `PySquashfsImage.file.Directory.find` | دالة |
| `بي_سكواشفس_يماج_ملف_ديريكتوري_ريتير` | `PySquashfsImage.file.Directory.riter` | دالة |
| `بي_سكواشفس_يماج_ملف_ديريكتوري_سيليكت` | `PySquashfsImage.file.Directory.select` | دالة |
| `بي_سكواشفس_يماج_ملف_ديريكتوري_يتيردير` | `PySquashfsImage.file.Directory.iterdir` | دالة |
| `بي_سكواشفس_يماج_ملف_ريجولار_ملف` | `PySquashfsImage.file.RegularFile` | دالة |
| `بي_سكواشفس_يماج_ملف_ريجولار_ملف_اقرأ_بايتات` | `PySquashfsImage.file.RegularFile.read_bytes` | دالة |
| `بي_سكواشفس_يماج_ملف_ريجولار_ملف_اقرأ_نص` | `PySquashfsImage.file.RegularFile.read_text` | دالة |
| `بي_سكواشفس_يماج_ملف_ريجولار_ملف_تكرار_بايتات` | `PySquashfsImage.file.RegularFile.iter_bytes` | دالة |
| `بي_سكواشفس_يماج_ملف_سوكيت` | `PySquashfsImage.file.Socket` | دالة |
| `بي_سكواشفس_يماج_ملف_سيملينك` | `PySquashfsImage.file.Symlink` | دالة |
| `بي_سكواشفس_يماج_ملف_سيملينك_ريدلينك` | `PySquashfsImage.file.Symlink.readlink` | دالة |
| `بي_سكواشفس_يماج_ملف_ملف` | `PySquashfsImage.file.File` | دالة |
| `بي_سكواشفس_يماج_وتيل_تشيك_سوبير` | `PySquashfsImage.util.check_super` | دالة |
| `بي_سكواشفس_يماج_وتيل_جد_سوبيربلوكس` | `PySquashfsImage.util.find_superblocks` | دالة |
| `بي_سكواشفس_يماج_يكستراكت_ابروبريات_وماسك` | `PySquashfsImage.extract.appropriate_umask` | دالة |
| `بي_سكواشفس_يماج_يكستراكت_اكتب_ملف` | `PySquashfsImage.extract.write_file` | دالة |
| `بي_سكواشفس_يماج_يكستراكت_ضبط_اتريبوتيس` | `PySquashfsImage.extract.set_attributes` | دالة |
| `بي_سكواشفس_يماج_يكستراكت_ونلينك` | `PySquashfsImage.extract.unlink` | دالة |
| `بي_سكواشفس_يماج_يكستراكت_يكستراكت_دير` | `PySquashfsImage.extract.extract_dir` | دالة |
| `بي_سكواشفس_يماج_يكستراكت_يكستراكت_ملف` | `PySquashfsImage.extract.extract_file` | دالة |
| `بي_سكواشفس_يماج_ستروكتور_ينود_سكواشفس_ينفاليد_XATTR` | `PySquashfsImage.structure.inode.SQUASHFS_INVALID_XATTR` | ثابت |
| `بي_سكواشفس_يماج_سكواشفس_ميتاداتا_SIZE` | `PySquashfsImage.SQUASHFS_METADATA_SIZE` | ثابت |
| `بي_سكواشفس_يماج_سكواشفس_ينفاليد_BLK` | `PySquashfsImage.SQUASHFS_INVALID_BLK` | ثابت |
| `بي_سكواشفس_يماج_سكواشفس_ينفاليد_FRAG` | `PySquashfsImage.SQUASHFS_INVALID_FRAG` | ثابت |
| `بي_سكواشفس_يماج_كساتر_سكواشفس_ينفاليد_BLK` | `PySquashfsImage.xattr.SQUASHFS_INVALID_BLK` | ثابت |
| `بي_سكواشفس_يماج_كساتر_سكواشفس_ينفاليد_XATTR` | `PySquashfsImage.xattr.SQUASHFS_INVALID_XATTR` | ثابت |
| `بي_سكواشفس_يماج_كونست_DATA_بوفير_افتراضي` | `PySquashfsImage.const.DATA_BUFFER_DEFAULT` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_CHECK` | `PySquashfsImage.const.SQUASHFS_CHECK` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_GUIDS` | `PySquashfsImage.const.SQUASHFS_GUIDS` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_MAGIC` | `PySquashfsImage.const.SQUASHFS_MAGIC` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_MAJOR` | `PySquashfsImage.const.SQUASHFS_MAJOR` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_MINOR` | `PySquashfsImage.const.SQUASHFS_MINOR` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_NAME_LEN` | `PySquashfsImage.const.SQUASHFS_NAME_LEN` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_START` | `PySquashfsImage.const.SQUASHFS_START` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_UIDS` | `PySquashfsImage.const.SQUASHFS_UIDS` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_USED_BLK` | `PySquashfsImage.const.SQUASHFS_USED_BLK` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_كومبريسيد_BIT` | `PySquashfsImage.const.SQUASHFS_COMPRESSED_BIT` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_كومبريسيد_BIT_BLOCK` | `PySquashfsImage.const.SQUASHFS_COMPRESSED_BIT_BLOCK` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_ميتاداتا_LOG` | `PySquashfsImage.const.SQUASHFS_METADATA_LOG` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_ميتاداتا_SIZE` | `PySquashfsImage.const.SQUASHFS_METADATA_SIZE` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد` | `PySquashfsImage.const.SQUASHFS_INVALID` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد_BLK` | `PySquashfsImage.const.SQUASHFS_INVALID_BLK` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد_FRAG` | `PySquashfsImage.const.SQUASHFS_INVALID_FRAG` | ثابت |
| `بي_سكواشفس_يماج_كونست_سكواشفس_ينفاليد_XATTR` | `PySquashfsImage.const.SQUASHFS_INVALID_XATTR` | ثابت |
| `بي_سكواشفس_يماج_كونست_فراجمينت_بوفير_افتراضي` | `PySquashfsImage.const.FRAGMENT_BUFFER_DEFAULT` | ثابت |
| `بي_سكواشفس_يماج_كونست_كومبريسيون_LZ4` | `PySquashfsImage.const.Compression.LZ4` | ثابت |
| `بي_سكواشفس_يماج_كونست_كومبريسيون_LZMA` | `PySquashfsImage.const.Compression.LZMA` | ثابت |
| `بي_سكواشفس_يماج_كونست_كومبريسيون_LZO` | `PySquashfsImage.const.Compression.LZO` | ثابت |
| `بي_سكواشفس_يماج_كونست_كومبريسيون_NO` | `PySquashfsImage.const.Compression.NO` | ثابت |
| `بي_سكواشفس_يماج_كونست_كومبريسيون_XZ` | `PySquashfsImage.const.Compression.XZ` | ثابت |
| `بي_سكواشفس_يماج_كونست_كومبريسيون_ZLIB` | `PySquashfsImage.const.Compression.ZLIB` | ثابت |
| `بي_سكواشفس_يماج_كونست_كومبريسيون_ZSTD` | `PySquashfsImage.const.Compression.ZSTD` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_DIR` | `PySquashfsImage.const.Type.DIR` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_FIFO` | `PySquashfsImage.const.Type.FIFO` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_FILE` | `PySquashfsImage.const.Type.FILE` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_LDIR` | `PySquashfsImage.const.Type.LDIR` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_LFIFO` | `PySquashfsImage.const.Type.LFIFO` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_LREG` | `PySquashfsImage.const.Type.LREG` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_بلكديف` | `PySquashfsImage.const.Type.BLKDEV` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_تشرديف` | `PySquashfsImage.const.Type.CHRDEV` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_سوكيت` | `PySquashfsImage.const.Type.SOCKET` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_سيملينك` | `PySquashfsImage.const.Type.SYMLINK` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_لبلكديف` | `PySquashfsImage.const.Type.LBLKDEV` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_لتشرديف` | `PySquashfsImage.const.Type.LCHRDEV` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_لسوكيت` | `PySquashfsImage.const.Type.LSOCKET` | ثابت |
| `بي_سكواشفس_يماج_كونست_نوع_لسيملينك` | `PySquashfsImage.const.Type.LSYMLINK` | ثابت |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_CHECK` | `PySquashfsImage.macro.SQUASHFS_CHECK` | ثابت |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_BIT` | `PySquashfsImage.macro.SQUASHFS_COMPRESSED_BIT` | ثابت |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_كومبريسيد_BIT_BLOCK` | `PySquashfsImage.macro.SQUASHFS_COMPRESSED_BIT_BLOCK` | ثابت |
| `بي_سكواشفس_يماج_ماكرو_سكواشفس_ميتاداتا_SIZE` | `PySquashfsImage.macro.SQUASHFS_METADATA_SIZE` | ثابت |
| `بي_سكواشفس_يماج_وتيل_MAGIC_BYTES` | `PySquashfsImage.util.MAGIC_BYTES` | ثابت |
| `بي_سكواشفس_يماج_وتيل_سكواشفس_MAGIC` | `PySquashfsImage.util.SQUASHFS_MAGIC` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_EPERM` | `PySquashfsImage.extract.EPERM` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_S_IFBLK` | `PySquashfsImage.extract.S_IFBLK` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_S_IFCHR` | `PySquashfsImage.extract.S_IFCHR` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_S_IFIFO` | `PySquashfsImage.extract.S_IFIFO` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_S_IWUSR` | `PySquashfsImage.extract.S_IWUSR` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_S_يفسوك` | `PySquashfsImage.extract.S_IFSOCK` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_يكسيست` | `PySquashfsImage.extract.EEXIST` | ثابت |
| `بي_سكواشفس_يماج_يكستراكت_ينوينت` | `PySquashfsImage.extract.ENOENT` | ثابت |
