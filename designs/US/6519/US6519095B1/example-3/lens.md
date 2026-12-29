# Zoom lens, 8 elements, 39.322 to 151.378 mm, f/4.58 to 12.91

- lens: US6519095B1/example-3
- source: US6519095B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.322 to 151.378
- f_number: 4.58 to 12.91
- half_field_deg: 27.95 to 8.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 39.322 to 151.378 mm at f/4.58 to 12.91, with a half field of
27.95 to 8.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.322 | 4.581 | 27.95 | 1.866 | 10.544 | 7.234449 |
| 2 | 75.659 | 7.404 | 15.7 | 6.43 | 4.842 | 26.916231 |
| 3 | 151.378 | 12.913 | 8.1 | 10.05 | 0.86 | 66.020312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.733 | 3.35 | 1.497 / 81.54 | element 1 |
| 2 | -33.28 | 0.1 | air |  |
| 3 | -35.98 | 1.15 | 1.7725 / 49.6 | element 2 |
| 4 | 59.514 | d4 | air |  |
| 5 | -34.69 | 1 | 1.8061 / 40.92 | element 3 |
| 6 | 32.528 | 0.1 | air |  |
| 7 | 30.064 | 1.5 | 1.68893 / 31.07 | element 4 |
| 8 | -83.165 | 1 | air | asphere |
| 9 | infinity | 2.395 | air | stop |
| 10 | 128.061 | 2.09 | 1.497 / 81.54 | element 5 |
| 11 | -13.458 | d11 | air |  |
| 12 | -13.622 | 1 | 1.7725 / 49.6 | element 6 |
| 13 | -38.242 | 0.468 | air |  |
| 14 | -38.789 | 2.788 | 1.78472 / 25.68 | element 7, asphere |
| 15 | -17.141 | 1.4 | air |  |
| 16 | -10.808 | 1.1 | 1.72916 / 54.68 | element 8, asphere |
| 17 | -52.968 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.2163E-04 | -3.817E-06 | 4.6157E-07 | -1.4655E-08 |
| 14 | 0 | -3.3546E-06 | 2.1515E-07 | -2.4505E-12 | -8.0695E-11 |
| 16 | 0 | 8.2952E-05 | 7.6254E-07 | -1.6051E-08 | 2.3594E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.322 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.234 | mm | 0.0289 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 75.659 | mm | 0.303 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.918 | mm | 0.108 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 151.378 | mm | 0.606 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.005 | mm | 0.264 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
