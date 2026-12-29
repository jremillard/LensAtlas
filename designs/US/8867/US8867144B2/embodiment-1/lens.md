# Zoom lens, 23 elements, 71.8 to 194.5 mm, f/2.9

- lens: US8867144B2/embodiment-1
- source: US8867144B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 194.5
- f_number: 2.9
- half_field_deg: 16.86 to 6.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Inner focusing telephotographing zoom lens". It has
23 elements with spherical surfaces only. The focal length is 71.8 to 194.5 mm at f/2.9, with a half
field of 16.86 to 6.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d10 | d17 | d22 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.8 | 2.9 | 16.855 | 2.2014 | 20.5031 | 21.2237 | 17.8225 | 57.005 |
| 2 | 118 | 2.9 | 10.25 | 25.5869 | 13.5 | 13.7979 | 8.8658 | 57.005 |
| 3 | 194.5 | 2.9 | 6.21 | 39.7471 | 18.9574 | 1.5461 | 1.5 | 57.005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.7102 | 2 | 1.8061 / 33.27 | element 1 |
| 2 | 77.3487 | 8.55 | 1.437 / 95.1 | element 2 |
| 3 | 537.2688 | 0.2 | air |  |
| 4 | 116.5358 | 4.6988 | 1.497 / 81.61 | element 3 |
| 5 | 298.9745 | 0.2 | air |  |
| 6 | 84.2299 | 8.2046 | 1.497 / 81.61 | element 4 |
| 7 | 3112.4218 | d7 | air |  |
| 8 | -2017.5362 | 3.5529 | 1.90366 / 31.31 | element 5 |
| 9 | -106.5734 | 1.5 | 1.6968 / 55.46 | element 6 |
| 10 | 51.7905 | d10 | air |  |
| 11 | 226.3153 | 1.3 | 1.618 / 63.39 | element 7 |
| 12 | 60.1827 | 3.2285 | air |  |
| 13 | 407.1084 | 1.3 | 1.48749 / 70.44 | element 8 |
| 14 | 40.0019 | 4.8 | 1.80518 / 25.46 | element 9 |
| 15 | 205.8653 | 3.1602 | air |  |
| 16 | -66.4978 | 1.3 | 1.83481 / 42.72 | element 10 |
| 17 | 230.8342 | d17 | air |  |
| 18 | 378.2306 | 3.8 | 1.7725 / 49.62 | element 11 |
| 19 | -93.1471 | 0.2 | air |  |
| 20 | 49.2255 | 9.6077 | 1.48749 / 70.44 | element 12 |
| 21 | -52.6701 | 1.3 | 1.83481 / 42.72 | element 13 |
| 22 | 497.7462 | d22 | air |  |
| 23 | infinity | 3.8462 | air | stop |
| 24 | 48.2164 | 7.9959 | 1.72916 / 54.67 | element 14 |
| 25 | -113.7175 | 0.2 | air |  |
| 26 | 45.1106 | 4.5932 | 1.497 / 81.61 | element 15 |
| 27 | 163.1315 | 1.8091 | air |  |
| 28 | -99.0801 | 1.5 | 1.8061 / 33.27 | element 16 |
| 29 | 26.4891 | 8.349 | 1.497 / 81.61 | element 17 |
| 30 | -86.0385 | 1.7067 | air |  |
| 31 | -133.2957 | 3.7 | 1.80518 / 25.46 | element 18 |
| 32 | -33.1117 | 1 | 1.56883 / 56.04 | element 19 |
| 33 | 99.7696 | 1.8312 | air |  |
| 34 | -78.7563 | 1 | 1.60342 / 38.01 | element 20 |
| 35 | 40.8845 | 3 | air |  |
| 36 | 118.2041 | 7.5038 | 1.698 / 55.46 | element 21 |
| 37 | -39.085 | 2.5092 | air |  |
| 38 | -29.1014 | 1.3 | 1.90366 / 31.31 | element 22 |
| 39 | -101.842 | 0.2 | air |  |
| 40 | 160.349 | 3.9189 | 1.84666 / 23.78 | element 23 |
| 41 | -80.3525 | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.005 | mm | 0.228 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 118 | mm | 0.472 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.005 | mm | 0.228 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 194.5 | mm | 0.778 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.005 | mm | 0.228 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008867144_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_2` (calculated 56.7526). A
  number in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the plots of the patent are labelled up to these angles.
