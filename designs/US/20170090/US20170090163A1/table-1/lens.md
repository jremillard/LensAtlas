# Zoom lens, 23 elements, 51.52 to 135.96 mm, f/2.88

- lens: US20170090163A1/table-1
- source: US20170090163A1
- example: Table 1 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.52 to 135.96
- f_number: 2.88
- half_field_deg: 15.3 to 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "REAR CONVERTOR LENS AND IMAGING APPARATUS". It
has 23 elements with spherical surfaces only. The focal length is 51.52 to 135.96 mm at f/2.88, with
a half field of 15.3 to 5.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 51.52 | 2.88 | 15.3 | 1.39 | 14.3 | 27.99 |
| 2 | 83.69 | 2.89 | 9.4 | 19.54 | 9.95 | 14.19 |
| 3 | 135.96 | 2.88 | 5.8 | 31.16 | 2.69 | 9.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 314.4308 | 2.29 | 1.801 / 34.97 | element 1 |
| 2 | 80.863 | 7.4 | 1.497 / 81.54 | element 2 |
| 3 | -411.8253 | 0.2 | air |  |
| 4 | 70.8095 | 7.1 | 1.43875 / 94.94 | element 3 |
| 5 | infinity | 0.2 | air |  |
| 6 | 69.9388 | 5.24 | 1.497 / 81.54 | element 4 |
| 7 | 243.2625 | d7 | air |  |
| 8 | 97.335 | 6.28 | 1.72047 / 34.71 | element 5 |
| 9 | -44.443 | 1.54 | 1.6223 / 53.17 | element 6 |
| 10 | 24.5106 | 5.6 | air |  |
| 11 | -67.3261 | 1.41 | 1.497 / 81.54 | element 7 |
| 12 | 26.821 | 4 | 1.84661 / 23.88 | element 8 |
| 13 | 128.9145 | 3.13 | air |  |
| 14 | -31.5621 | 1.2 | 1.91082 / 35.25 | element 9 |
| 15 | 268.8915 | d15 | air |  |
| 16 | -454.7411 | 2.85 | 1.801 / 34.97 | element 10 |
| 17 | -44.3534 | 0.1 | air |  |
| 18 | 73.4584 | 4.26 | 1.618 / 63.33 | element 11 |
| 19 | -43.207 | 1.17 | 1.80518 / 25.42 | element 12 |
| 20 | infinity | d20 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 27.8674 | 7.05 | 1.497 / 81.54 | element 13 |
| 23 | -58.7589 | 0.15 | air |  |
| 24 | 34.5685 | 2.57 | 1.65412 / 39.68 | element 14 |
| 25 | 84.5573 | 1.8 | air |  |
| 26 | -50.7158 | 1.1 | 1.90366 / 31.31 | element 15 |
| 27 | 23.983 | 5.21 | 1.497 / 81.54 | element 16 |
| 28 | -62.4364 | 2.8 | air |  |
| 29 | 452.2104 | 3.76 | 1.80518 / 25.42 | element 17 |
| 30 | -23.371 | 0.96 | 1.58913 / 61.13 | element 18 |
| 31 | 39.4316 | 2.48 | air |  |
| 32 | -40.896 | 1 | 1.801 / 34.97 | element 19 |
| 33 | 60.144 | 3.97 | air |  |
| 34 | 53.07 | 5.36 | 1.8 / 29.84 | element 20 |
| 35 | -37.6531 | 4.95 | air |  |
| 36 | 49.5305 | 6.46 | 1.48749 / 70.24 | element 21 |
| 37 | -26.093 | 1.31 | 1.80518 / 25.42 | element 22 |
| 38 | -92.8937 | 4.4 | air |  |
| 39 | -27.4751 | 1.26 | 1.91082 / 35.25 | element 23 |
| 40 | -40.9228 | 26.4281 | air |  |
| 41 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 42 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.52 | mm | 0.206 | printed | the lens table of Table 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | the lens table of Table 1 |
| f_2 | focal length | position 2 | 83.69 | mm | 0.335 | printed | the lens table of Table 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1 | mm | 0.051 | printed | the lens table of Table 1 |
| f_3 | focal length | position 3 | 135.96 | mm | 0.544 | printed | the lens table of Table 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.068 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20170090163_Example01MLP.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
