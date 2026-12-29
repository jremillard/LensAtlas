# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.97 to 4.47

- lens: US6483648B1/example-6
- source: US6483648B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.97 to 4.47
- half_field_deg: 37 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.97 to 4.47, with a half field of 37
to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.97 | 37 | 1.2 | 23.4 | 2.599 | 21.882 | 33.267866 |
| 2 | 45.5 | 3.989 | 12.45 | 21.354 | 8.452 | 11.782 | 14.642 | 45.348386 |
| 3 | 140.5 | 4.474 | 4.1 | 33.39 | 1.122 | 38.777 | 1.9 | 43.632269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.508 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 46.109 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -437.067 | 1.14 | air |  |
| 4 | 38.017 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 152.472 | d5 | air |  |
| 6 | -175.257 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 17.553 | 5.848 | air |  |
| 8 | -27.666 | 0.8 | 1.801 / 34.97 | element 5, asphere |
| 9 | 30.014 | 5.678 | 1.84666 / 23.78 | element 6 |
| 10 | -12.706 | 0.8 | 1.801 / 34.97 | element 7 |
| 11 | 126.853 | d11 | air |  |
| 12 | infinity | 0.85 | air | stop |
| 13 | 20.21 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 14 | -29.53 | d14 | air |  |
| 15 | -50.5 | 0.8 | 1.7859 / 44.2 | element 9 |
| 16 | 154.049 | d16 | air |  |
| 17 | 34.452 | 6.197 | 1.497 / 81.54 | element 10 |
| 18 | -27.657 | 0.7 | 1.80518 / 25.42 | element 11 |
| 19 | -90.725 | 1.09 | air |  |
| 20 | 49.917 | 2.821 | 1.62299 / 58.16 | element 12, asphere |
| 21 | -141.675 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.1081E-05 | -3.3915E-08 | 1.7112E-10 | 0 |
| 8 | 0 | -3.6433E-05 | -1.6965E-07 | -3.4629E-10 | 9.9705E-12 |
| 13 | 0 | -2.7823E-05 | -4.7812E-08 | 3.743E-10 | -3.5612E-12 |
| 20 | 0 | 7.65E-06 | -1.6751E-08 | 5.3713E-11 | -6.4434E-15 |
| 21 | 0 | 1.9595E-05 | -2.0028E-08 | 4.6375E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.268 | mm | 0.133 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.349 | mm | 0.181 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.632 | mm | 0.175 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
