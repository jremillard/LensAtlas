# Zoom lens, 6 elements, 4.75 to 16.622 mm, f/2.92 to 6.21

- lens: US7742235B2/example-i-lens-table-2
- source: US7742235B2
- example: Example I lens table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.622
- f_number: 2.92 to 6.21
- half_field_deg: 38.19 to 19.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.622 mm at f/2.92 to 6.21,
with a half field of 38.19 to 19.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7501 | 2.91852 | 38.194 | 12.9102 | 2.7747 | 3.9251 | 0.893289 |
| 2 | 8.7829 | 4.00202 | 19.097 | 5.3058 | 8.9448 | 3.1862 | 0.867001 |
| 3 | 16.6225 | 6.20607 | 19.097 | 1.356 | 19.0009 | 1.101 | 0.909834 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.39832 | 1 | 1.90366 / 31.3 | element 1 |
| 2 | 4.97707 | 1.5133 | air | asphere |
| 3 | 9.90846 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 25.65453 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.58435 | 2.5 | 1.883 / 40.8 | element 3, asphere |
| 7 | -126.19984 | 0.4 | 1.84032 / 24 | element 4 |
| 8 | 3.80605 | 0.4769 | air |  |
| 9 | 13.15784 | 1.1441 | 1.54422 / 65.1 | element 5 |
| 10 | -11.70916 | d10 | air |  |
| 11 | 11.95744 | 1.52 | 1.68863 | element 6, asphere |
| 12 | -269.00643 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.62102 | 9.92546E-04 | -1.40756E-05 | 4.25996E-07 | 1.33195E-08 | -8.10532E-10 | 1.45996E-11 |
| 3 | 0 | 1.02754E-04 | -5.88457E-06 | 9.71502E-08 | 2.50977E-08 | -1.28748E-09 | 2.2678E-11 |
| 6 | -0.216239 | -2.93181E-04 | 1.76984E-06 | -6.38403E-07 | 2.37553E-09 | 0 | 0 |
| 11 | 0 | 5.15062E-04 | -1.07227E-05 | 5.16505E-07 | 0 | 0 | 0 |
| 12 | 0 | 9.65716E-04 | -3.51255E-05 | 1.27827E-06 | -1.52609E-08 | -1.44118E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7501 | mm | 0.019 | printed | lens table of Example I lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89332 | mm | 0.006 | printed | lens table of Example I lens table 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.194 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 2 in text.md |
| f_2 | focal length | position 2 | 8.7829 | mm | 0.0351 | printed | lens table of Example I lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86705 | mm | 0.006 | printed | lens table of Example I lens table 2 in text.md |
| f_3 | focal length | position 3 | 16.6225 | mm | 0.0665 | printed | lens table of Example I lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.90992 | mm | 0.00831 | printed | lens table of Example I lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
