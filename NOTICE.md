# Credits and rights

## LensLibrary

This project grew out of [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen, a
collection of lens designs as Zemax files, published under the MIT license:

> Copyright (c) 2021 Nathan Hagen

These lens files are made from its Zemax files and Zemax reports, some with corrections that each file
names. All of them have `reading: LensLibrary` in their header:

- everything in `designs/collections/LensLibrary/`
- the folders below `designs/US/` whose names start with `library-`
- `table-1` and `table-4` to `table-7` of `designs/US/7023/US7023622B2/`

All other lens files were written from their sources.

## lens-designs.com

Zemax files of [lens-designs.com](https://www.lens-designs.com/) by Daniel J. Reiley helped to find and to
check lenses in patents. The notes of each `lens.md` name the file, its page, the day it was downloaded and,
if the file says so, who prepared it. Many were prepared by Bill Claff of
[PhotonsToPhotos](https://www.photonstophotos.net/). The numbers in the lens files are those of the patents.
The files are published [under the MIT license](https://www.lens-designs.com/note-on-ip):

> The MIT License (MIT)
>
> Copyright (c) 2014, Daniel J. Reiley
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
> associated documentation files (the "Software"), to deal in the Software without restriction, including
> without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the
> following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial
> portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT
> LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO
> EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
> IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR
> THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Coatings

The material data in `coatings/materials/` come from [refractiveindex.info](https://refractiveindex.info) by
Mikhail N. Polyanskiy, published [under CC0](https://creativecommons.org/publicdomain/zero/1.0/). Two coatings are from
papers under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); each `source.md` names the authors.
Only the numbers of the layers and the printed values were taken over.

## What the MIT license covers

It covers the `lens.md` and `source.md` files, the curves read from plots, the models, the results
and the tools.

It does not cover the source material:

- `text.md` and `figures/` below `designs/US/` are taken from published United States patents.
- `text.md` below `coatings/US/` is taken from published United States patents.
- `designs/papers/2023/10.3390_mi15010064/text.md` is by Wen-Shing Sun, Chuen-Lin Tien, Yi-Hong Liu,
  Guan-Er Huang, Ying-Shun Hsu and Yi-Lun Su, licensed under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The designs can be protected by patents that are still in force. The files are for study and for
testing software, not a permission to make the lenses.
