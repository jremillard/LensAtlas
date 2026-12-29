# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-5
- source: US5684638A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having high zoom
ratio". It has 5 elements and 4 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to 9.2,
with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 16.486 | 8.735617 |
| 2 | 63 | 6.5 | 18.9 | 8.099 | 33.11317 |
| 3 | 105 | 9.2 | 11.6 | 3 | 74.068216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1394.133 | 2 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 44.644 | 5.3 | air | asphere |
| 3 | 56.156 | 4.7 | 1.76182 / 26.52 | element 2 |
| 4 | 25.279 | 4.5 | 1.56873 / 63.16 | element 3 |
| 5 | -14.307 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -38.549 | 3 | 1.58423 / 30.49 | element 4, asphere |
| 8 | -21.698 | 5 | air |  |
| 9 | -12.441 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 10 | -88.507 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.726E-05 | 2.5263E-07 | -4.5071E-09 | 7.4162E-12 |
| 2 | 0 | 9.8923E-05 | 8.0122E-07 | -4.3554E-10 | 2.2974E-11 |
| 7 | -0.0018 | 2.0309E-05 | 8.9655E-08 | 2.9179E-09 | -2.581E-11 |
| 9 | -0.2174 | -4.0955E-06 | -5.438E-08 | -1.6811E-09 | 9.6896E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.1 | mm | 0.132 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.1 | mm | 0.296 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
