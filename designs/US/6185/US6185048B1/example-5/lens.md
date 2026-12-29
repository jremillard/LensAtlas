# Zoom lens, 9 elements, 5.34 to 15.34 mm, f/2.79 to 4.48

- lens: US6185048B1/example-5
- source: US6185048B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.34 to 15.34
- f_number: 2.79 to 4.48
- half_field_deg: 32.45 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 5.34 to 15.34 mm at f/2.79 to 4.48, with a half field of
32.45 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.34 | 2.79 | 32.45 | 0.983 | 7.26 | 5.781 | 2.14 | 5.184361 |
| 2 | 9.26 | 3.36 | 20.15 | 4.951 | 3.292 | 3.776 | 3.006 | 6.322101 |
| 3 | 15.34 | 4.48 | 12.5 | 6.943 | 1.3 | 0.936 | 3.335 | 8.836328 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.0276 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 13.5393 | 3.589 | 1.60311 / 60.64 | element 2 |
| 3 | -422.2925 | d3 | air |  |
| 4 | -644.156 | 0.84 | 1.7725 / 49.6 | element 3 |
| 5 | 4.6769 | 1.796 | air |  |
| 6 | 12.4221 | 1.76 | 1.80518 / 25.42 | element 4 |
| 7 | infinity | 0.3 | air | asphere |
| 8 | -19.3978 | 0.8 | 1.51633 / 64.14 | element 5 |
| 9 | 112.3274 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 7.4109 | 2.727 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -19.0346 | 0.15 | air |  |
| 13 | 8.1629 | 2.046 | 1.72916 / 54.68 | element 7 |
| 14 | 103.6201 | 0.15 | air |  |
| 15 | 14.0489 | 0.7 | 1.84666 / 23.78 | element 8 |
| 16 | 3.9993 | d16 | air |  |
| 17 | 10.7947 | 1.676 | 1.58913 / 61.14 | element 9, asphere |
| 18 | 244.0022 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.8146E-04 | -3.5256E-07 | -1.11E-06 | 9.7216E-09 |
| 11 | -0.2184 | -6.0173E-04 | -3.9633E-06 | 5.171E-07 | -1.9276E-08 |
| 17 | 0 | -9.0648E-05 | 1.6145E-05 | -1.1806E-06 | 1.0627E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.34 | mm | 0.0214 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.26 | mm | 0.037 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 15.34 | mm | 0.0614 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
