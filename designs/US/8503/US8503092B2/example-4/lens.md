# Zoom lens, 10 elements, 9.06 to 25.4 mm, f/2.87 to 5.05

- lens: US8503092B2/example-4
- source: US8503092B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 25.4
- f_number: 2.87 to 5.05
- half_field_deg: 44.65 to 18.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method of
manufacturing zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 9.06 to
25.4 mm at f/2.87 to 5.05, with a half field of 44.65 to 18.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.05996 | 2.87254 | 44.6549 | 15.59673 | 9.1398 | 9.83843 | 0.838027 |
| 2 | 17.69991 | 4.02099 | 25.4785 | 0.88574 | 6.57143 | 19.91397 | 0.838028 |
| 3 | 25.40001 | 5.05298 | 18.2893 | 0.76427 | 1.2 | 28.8936 | 0.837905 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.8376 | 1.5 | 1.8061 / 40.71 | element 1 |
| 2 | 9.2768 | 6.5 | air | asphere |
| 3 | 175.0898 | 1 | 1.729157 / 54.68 | element 2 |
| 4 | 23.9322 | 1.5 | air |  |
| 5 | 20.0633 | 3.3 | 1.805181 / 25.42 | element 3 |
| 6 | 99.772 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 22.732 | 1 | 1.592014 / 67.02 | element 4, asphere |
| 9 | 32.5585 | 2 | 1.618 / 63.33 | element 5 |
| 10 | -34.8847 | 1.1 | air |  |
| 11 | infinity | 1 | air |  |
| 12 | 9.2861 | 2.9 | 1.772499 / 49.6 | element 6 |
| 13 | 665.9355 | 1 | 1.800999 / 34.97 | element 7 |
| 14 | 7.8954 | 1.3 | air |  |
| 15 | 64.4515 | 1 | 1.882997 / 40.76 | element 8 |
| 16 | 8.5043 | 3 | 1.49782 / 82.52 | element 9 |
| 17 | -15.6727 | d17 | air |  |
| 18 | 48.3299 | 2.7 | 1.603001 / 65.44 | element 10, asphere |
| 19 | -97.7082 | 2.82 | air |  |
| 20 | infinity | 1.59 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.4926 | 7.9141E-06 | 1.132E-07 |
| 8 | 0 | -4.1738E-05 | -8.3164E-08 |
| 18 | 0 | 2.4155E-06 | 8.0301E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.05996 | mm | 0.0362 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.83806 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.6549 deg, position 1 | 8.35 | mm | 0.167 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 17.69991 | mm | 0.0708 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.83801 | mm | 0.00885 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 25.40001 | mm | 0.102 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8378 | mm | 0.0127 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
