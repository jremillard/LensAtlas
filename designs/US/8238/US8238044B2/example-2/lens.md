# Camera lens, 15 elements, 169.987 mm, f/2.5

- lens: US8238044B2/example-2
- source: US8238044B2
- example: Example 2 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 169.987
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, imaging apparatus, and method for
manufacturing imaging lens". It has 15 elements with spherical surfaces only. The focal length is
169.987 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 46.5661 behind surface 16, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.2162 | 10.5 | 1.6779 / 55.4 | element 1 |
| 2 | -384.5087 | 0.9043 | air |  |
| 3 | 74.2569 | 14 | 1.49782 / 82.52 | element 2 |
| 4 | 1721.783 | 1.8085 | air |  |
| 5 | -789.7207 | 3.1649 | 1.7495 / 35.04 | element 3 |
| 6 | 257.0044 | 11.818 | air |  |
| 7 | 201.545 | 5 | 1.456 / 91.2 | element 4 |
| 8 | -760.5152 | 0.1 | air |  |
| 9 | 60.3722 | 3.1649 | 1.70154 / 41.17 | element 5 |
| 10 | 31.6491 | 10 | 1.49782 / 82.52 | element 6 |
| 11 | 89.1239 | 4.00001 | air |  |
| 12 | -649.9643 | 2.5319 | 1.603001 / 65.44 | element 7 |
| 13 | 53.1965 | 5 | air |  |
| 14 | -125.0621 | 2.4415 | 1.588245 / 62.06 | element 8 |
| 15 | 33.658 | 4 | 1.805181 / 25.43 | element 9 |
| 16 | 55.7399 | 54.76607 | air |  |
| 17 | 69.9907 | 7.5 | 1.618 / 63.37 | element 10 |
| 18 | -104.2598 | 0.4521 | air |  |
| 19 | 211.9953 | 6.5106 | 1.456 / 91.2 | element 11 |
| 20 | -60.8154 | 1.6277 | 1.84666 / 23.78 | element 12 |
| 21 | -195.3139 | 34.7003 | air |  |
| 22 | -66.8968 | 1.8085 | 1.7495 / 35.04 | element 13 |
| 23 | 55 | 2.8101 | air |  |
| 24 | 262.6091 | 3.8 | 1.755199 / 27.51 | element 14 |
| 25 | -543.4102 | 0.0904 | air |  |
| 26 | 66.7147 | 5.5 | 1.805181 / 25.43 | element 15 |
| 27 | -135.4887 | 43.9357 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 169.98735 | mm | 0.68 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 43.9357 | mm | 0.176 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US08238044-2.ZMX` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The
  printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 23: 2.8101 here, 2.7101 there.
- Field: the plots of the patent are labelled up to this height.
