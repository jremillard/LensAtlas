# Camera lens, 14 elements, 104 mm, f/2.88

- lens: US7218457B2/example-3
- source: US7218457B2
- example: Example 3 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 104
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Interchangeable lens". It has 14 elements with
spherical surfaces only. The focal length is 104 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 21.449 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.481 | 4.8268 | 1.7725 / 49.61 | element 1 |
| 2 | -190.5454 | 0.2 | air |  |
| 3 | 49.725 | 5.0443 | 1.61272 / 58.75 | element 2 |
| 4 | 328.1282 | 3.2512 | air |  |
| 5 | -301.4048 | 1.3 | 1.71736 / 29.52 | element 3 |
| 6 | 36.6648 | 0.2601 | air |  |
| 7 | 39.1876 | 5.0203 | 1.7725 / 49.61 | element 4 |
| 8 | infinity | 3 | air |  |
| 9 | -184.4593 | 1.1 | 1.58267 / 46.43 | element 5 |
| 10 | 27.3895 | 4.0524 | air |  |
| 11 | -173.3863 | 1.2519 | 1.53172 / 48.87 | element 6 |
| 12 | 26.3938 | 4.0212 | 1.80518 / 25.43 | element 7 |
| 13 | 89.6909 | 38.4011 | air |  |
| 14 | infinity | 0 | air |  |
| 15 | 114.4253 | 3.0007 | 1.497 / 81.61 | element 8 |
| 16 | -114.4253 | 0.15 | air |  |
| 17 | 52.1409 | 1.1283 | 1.84666 / 23.78 | element 9 |
| 18 | 26.564 | 6.9913 | 1.62041 / 60.29 | element 10 |
| 19 | -77.9021 | 2 | air |  |
| 20 | 754.4676 | 1.1 | 1.8061 / 40.94 | element 11 |
| 21 | 21.4197 | 4.805 | 1.80518 / 25.43 | element 12 |
| 22 | 37.4268 | 8.821 | air |  |
| 23 | -27.164 | 1.1 | 1.51823 / 58.96 | element 13 |
| 24 | -51.22 | 0.15 | air |  |
| 25 | 88.6706 | 4.9019 | 1.7859 / 44.2 | element 14 |
| 26 | -88.6706 | 53.12017 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104 | mm | 0.416 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 53.12017 | mm | 0.212 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US007218457_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 6: 0.2601 here, 0.3101 there.
- Field: the plots of the patent are labelled up to this height.
