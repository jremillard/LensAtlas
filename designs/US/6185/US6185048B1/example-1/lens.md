# Zoom lens, 7 elements, 5.5 to 15.94 mm, f/2.79 to 4.22

- lens: US6185048B1/example-1
- source: US6185048B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 15.94
- f_number: 2.79 to 4.22
- half_field_deg: 31.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.5 to 15.94 mm at f/2.79 to 4.22, with a half field of 31.75
to 12.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.79 | 31.75 | 0.989 | 8.706 | 5.958 | 2.295 | 6.895211 |
| 2 | 9.52 | 3.39 | 19.65 | 4.786 | 4.91 | 2.921 | 4.273 | 7.953764 |
| 3 | 15.94 | 4.22 | 12.05 | 8.395 | 1.3 | 0.936 | 4.368 | 9.844294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3312 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.2714 | 0.55 | air |  |
| 3 | 19.0981 | 2.566 | 1.6968 / 55.53 | element 2 |
| 4 | -211.9146 | d4 | air |  |
| 5 | -99.9978 | 0.84 | 1.7725 / 49.6 | element 3 |
| 6 | 4.9137 | 1.765 | air |  |
| 7 | 16.3236 | 1.76 | 1.80518 / 25.42 | element 4 |
| 8 | 99.9991 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 4.9282 | 2.9 | 1.58913 / 61.18 | element 5, asphere |
| 11 | -21.5942 | 0.316 | air |  |
| 12 | 8.1812 | 0.7 | 1.84666 / 23.78 | element 6 |
| 13 | 3.9286 | d13 | air |  |
| 14 | 12.8501 | 2.1 | 1.6968 / 55.53 | element 7 |
| 15 | -35.275 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -6.0228E-04 | -8.2596E-06 | -2.9515E-08 | -3.1439E-08 |
| 10 | -0.2184 | -9.275E-04 | -4.4012E-06 | -3.1389E-07 | -2.1537E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.52 | mm | 0.0381 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15.94 | mm | 0.0638 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
