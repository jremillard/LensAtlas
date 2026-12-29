# Projection lens, 16 elements, 1 to 1.55 mm, f/2.5

- lens: US7889431B2/table-1
- source: US7889431B2
- example: Table 1 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.55
- f_number: 2.5
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujinon Corporation from the patent "Projection zoom lens and projection-type
display apparatus". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.55
mm at f/2.5, with a half field of 28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d21 | d23 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 28 | 1.1881 | 1.9621 | 0.7264 | 1.1611 | 0.0752 | -0.0002 |
| 2 | 1.301 | 2.5 | 22.2 | 0.9041 | 1.8072 | 0.2638 | 0.827 | 1.3107 | -0.0001 |
| 3 | 1.55 | 2.5 | 18.8 | 0.6675 | 1.7481 | 0.3094 | 0.1576 | 2.2303 | -0.0002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2656 | 0.3865 | 1.7725 / 49.6 | element 1 |
| 2 | 109.8433 | 0.0188 | air |  |
| 3 | 6.4512 | 0.1504 | 1.497 / 81.5 | element 2 |
| 4 | 2.1093 | 0.6346 | air |  |
| 5 | infinity | 0.1391 | 1.497 / 81.5 | element 3 |
| 6 | 2.2469 | 0.771 | air |  |
| 7 | -12.6358 | 0.1316 | 1.834 / 37.2 | element 4 |
| 8 | 3.9859 | d8 | air |  |
| 9 | -4.2975 | 0.2251 | 1.7552 / 27.5 | element 5 |
| 10 | -2.8809 | 0.015 | air |  |
| 11 | 4.8203 | 0.4078 | 1.834 / 37.2 | element 6 |
| 12 | 74.8489 | 0.4513 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 7.0046 | 0.1241 | 1.80518 / 25.4 | element 7 |
| 15 | 2.711 | d15 | air |  |
| 16 | 4.0899 | 0.1316 | 1.60342 / 38 | element 8 |
| 17 | 2.859 | 0.1128 | air |  |
| 18 | 3.0263 | 0.6186 | 1.58144 / 40.7 | element 9 |
| 19 | -3.5189 | 0.362 | air |  |
| 20 | -5.2141 | 0.1316 | 1.8061 / 40.9 | element 10 |
| 21 | 40.2257 | d21 | air |  |
| 22 | 5.6348 | 0.3373 | 1.497 / 81.5 | element 11 |
| 23 | -3.5773 | d23 | air |  |
| 24 | infinity | 0.2619 | air | stop |
| 25 | 1.5891 | 0.0752 | 1.51633 / 64.1 | element 12 |
| 26 | 1.2151 | 0.565 | air |  |
| 27 | -1.1576 | 0.0771 | 1.83481 / 42.7 | element 13 |
| 28 | infinity | 0.0301 | air |  |
| 29 | -6.8321 | 0.2493 | 1.497 / 81.5 | element 14 |
| 30 | -1.2917 | 0.4692 | air |  |
| 31 | 38.5029 | 0.408 | 1.497 / 81.5 | element 15 |
| 32 | -1.7523 | 0.015 | air |  |
| 33 | 3.3174 | 0.2937 | 1.497 / 81.5 | element 16 |
| 34 | -9.0475 | 0.8169 | air |  |
| 35 | infinity | 3.3 | 1.51633 / 64.1 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | the lens table of Table 1 |
| f_2 | focal length | position 2 | 1.301 | mm | 0.006 | printed | the lens table of Table 1 |
| f_3 | focal length | position 3 | 1.55 | mm | 0.0062 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07889431-1.zmx` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- The Zemax file is 24.5 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to these angles.
