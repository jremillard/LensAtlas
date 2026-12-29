# Zoom lens, 9 elements, 36 to 68 mm, f/4.1 to 5.7

- lens: US5592334A/example-1
- source: US5592334A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.1 to 5.7
- half_field_deg: 31 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 36 to 68 mm at f/4.1 to 5.7, with a half field of 31 to 17.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 31 | 4.442 | 14.339 | 9.546676 |
| 2 | 49.5 | 4.8 | 23.6 | 11.3 | 7.726 | 22.831396 |
| 3 | 68 | 5.7 | 17.6 | 16.859 | 2.416 | 40.596616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2168 | 1.4 | 1.72342 / 37.95 | element 1 |
| 2 | 22.7668 | 0.4 | air |  |
| 3 | 18.8228 | 3.5 | 1.497 / 81.61 | element 2 |
| 4 | 53.5197 | d4 | air |  |
| 5 | -23.9579 | 1 | 1.713 / 53.84 | element 3 |
| 6 | 32.6283 | 2.1289 | 1.80518 / 25.43 | element 4 |
| 7 | -9717.8768 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 52.3806 | 2.4 | 1.79952 / 42.24 | element 5 |
| 10 | -19.8623 | 1.4198 | air | asphere |
| 11 | -12.6935 | 1 | 1.76182 / 26.55 | element 6 |
| 12 | 174.4327 | 0.7543 | air |  |
| 13 | 131.1831 | 3.6899 | 1.618 / 63.38 | element 7 |
| 14 | -11.5615 | d14 | air | asphere |
| 15 | -34.5181 | 3.0689 | 1.84666 / 23.78 | element 8 |
| 16 | -21.9036 | 2.7527 | air |  |
| 17 | -17.8345 | 1.8 | 1.713 / 53.84 | element 9, asphere |
| 18 | 169.4993 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 4.6754E-05 | 3.6325E-07 | -2.3252E-09 | 9.5961E-11 |
| 14 | 0 | 2.5407E-05 | -9.4908E-08 | 4.9774E-09 | -3.572E-11 |
| 17 | 0 | 1.3893E-05 | 4.2734E-08 | -5.7248E-10 | 1.8097E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.546 | mm | 0.0382 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.832 | mm | 0.0913 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.598 | mm | 0.162 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
