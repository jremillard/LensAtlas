# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.24 to 4.43

- lens: US6483648B1/example-17
- source: US6483648B1
- example: Example 17, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.24 to 4.43
- half_field_deg: 37.15 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 6
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.24 to 4.43, with a half field of
37.15 to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.244 | 37.15 | 0.9 | 12.237 | 1.14 | 13.75 | 38.841205 |
| 2 | 44.216 | 3.675 | 12.6 | 20.777 | 4.382 | 11.256 | 7.615 | 52.619644 |
| 3 | 140.5 | 4.435 | 4 | 35 | 1.122 | 36.032 | 0.15 | 52.240378 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.826 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 43.617 | 8.3 | 1.497 / 81.54 | element 2 |
| 3 | -510.138 | 0.1 | air |  |
| 4 | 40.87 | 4.7 | 1.497 / 81.54 | element 3 |
| 5 | 254.034 | d5 | air |  |
| 6 | 54.673 | 0.85 | 1.72916 / 54.68 | element 4, asphere |
| 7 | 13.132 | 5.378 | air |  |
| 8 | -25.077 | 0.85 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 24.387 | 0.1 | air |  |
| 10 | 25.057 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -28.485 | 3.498 | air |  |
| 12 | -17.701 | 0.75 | 1.7725 / 49.6 | element 7 |
| 13 | 464.466 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 23.51 | 3.75 | 1.497 / 81.54 | element 8, asphere |
| 16 | -19.292 | d16 | air | asphere |
| 17 | -26.953 | 0.8 | 1.7725 / 49.6 | element 9 |
| 18 | 337.402 | d18 | air |  |
| 19 | 33.463 | 4.98 | 1.48749 / 70.23 | element 10 |
| 20 | -22.76 | 0.7 | 1.6668 / 33.05 | element 11 |
| 21 | -174.71 | 0.1 | air |  |
| 22 | 66.809 | 4.048 | 1.497 / 81.54 | element 12, asphere |
| 23 | -23.806 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.2997E-06 | 6.1402E-09 | 3.5468E-10 | 0 |
| 8 | 0 | 3.7305E-06 | 3.2973E-09 | -3.195E-09 | 1.8754E-11 |
| 15 | 0 | -4.9222E-05 | 1.5884E-08 | 1.0595E-10 | -8.3897E-13 |
| 16 | 0 | -7.1882E-06 | -2.3229E-08 | -6.0073E-10 | 3.788E-12 |
| 22 | 0 | -2.2483E-05 | -3.5594E-09 | -9.0793E-11 | -4.0807E-15 |
| 23 | 0 | 8.5333E-06 | -5.0694E-09 | -1.0354E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 17 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.84 | mm | 0.155 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 44.216 | mm | 0.177 | printed | lens table of Example 17 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.619 | mm | 0.21 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 17 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.237 | mm | 0.209 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the aspheric term A4 of surface 15 is -4.9222E-05, not -3.9222E-05; one
  digit is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 2, 6.9, 7.9, 28; at position 2 9.3, 9.9, 14, 83; at position 3
  9.4, 21, 26, 39 micrometers (rms radius); with the printed value they are 42, 43, 45, 50; 124,
  129, 132, 118; 456, 468, 479, 497. No other single wrong digit, sign or power of ten in the table
  does as well, and the printed focal lengths don't depend on this value.
