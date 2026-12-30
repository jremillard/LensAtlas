# Zoom lens, 13 elements, 46.014 to 244.134 mm, f/4.5 to 5.8

- lens: US9720214B2/example-2
- source: US9720214B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.014 to 244.134
- f_number: 4.5 to 5.8
- half_field_deg: 6.61 to 1.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 46.014 to
244.134 mm at f/4.5 to 5.8, with a half field of 6.61 to 1.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 46.014 | 4.501 | 6.6135 | 1.8 | 24.865 | 23.605 | 24.954042 |
| 2 | 107.74 | 5.271 | 2.866 | 45.58 | 6.912 | 15.142 | 39.801113 |
| 3 | 244.134 | 5.8 | 1.2685 | 75.334 | 2.572 | 1.995 | 55.376989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.536 | 3.672 | 1.48749 / 70.44 | element 1 |
| 2 | 435.993 | 0.178 | air |  |
| 3 | 65.725 | 1.2 | 1.8061 / 33.27 | element 2 |
| 4 | 44.55 | 5.68 | 1.497 / 81.61 | element 3 |
| 5 | 380.042 | d5 | air |  |
| 6 | 54.211 | 0.8 | 1.7725 / 49.62 | element 4 |
| 7 | 18.068 | 6.017 | air |  |
| 8 | 21.445 | 1.644 | 1.75211 / 25.05 | element 5 |
| 9 | 32.606 | d9 | air |  |
| 10 | infinity | 3.336 | air | stop |
| 11 | -54.944 | 0.8 | 1.6968 / 55.46 | element 6 |
| 12 | 22.4 | 0.879 | air |  |
| 13 | 21.949 | 2.402 | 1.75211 / 25.05 | element 7 |
| 14 | 40.249 | 2 | air |  |
| 15 | 30.135 | 3.192 | 1.48749 / 70.24 | element 8, asphere |
| 16 | -170.768 | 6.213 | air | asphere |
| 17 | -134.554 | 0.8 | 1.75211 / 25.05 | element 9 |
| 18 | 35.616 | 3.44 | 1.51823 / 58.96 | element 10 |
| 19 | -28.839 | 0.4 | air |  |
| 20 | 85.792 | 3.266 | 1.497 / 81.61 | element 11 |
| 21 | -23.513 | d21 | air |  |
| 22 | 444.302 | 1.681 | 1.84666 / 23.78 | element 12 |
| 23 | -51.604 | 0.81 | 1.6968 / 55.46 | element 13 |
| 24 | 21.202 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0 | 2.0338E-05 | 1.235E-07 |
| 16 | 0 | 6.6864E-05 | 2.195E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.014 | mm | 0.184 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.954 | mm | 0.0998 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 107.74 | mm | 0.431 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 244.134 | mm | 0.977 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
