# Miniature camera lens, 4 elements, 9.66 mm, f/2.8

- lens: US11768350B2/table-11
- source: US11768350B2
- example: Table 11, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.66
- f_number: 2.8
- half_field_deg: 11.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints
no focal length; the table gives 9.66 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.18055 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.544 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.544 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1194 | air |  |
| 4 | 2.4809 | 1.241 | 1.535 / 56 | element 1, asphere |
| 5 | -10.005 | 0.2107 | air | asphere |
| 6 | -5.9163 | 0.6414 | 1.615 / 25.9 | element 2, asphere |
| 7 | 2.6451 | 0.3611 | air | asphere |
| 8 | 32.2309 | 0.772 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -17.3757 | 0.0618 | air | asphere |
| 10 | 2.1068 | 0.5981 | 1.615 / 25.9 | element 4, asphere |
| 11 | 2.3614 | 4.31 | air | asphere |
| 12 | infinity | 0.21 | 1.5441 / 56 |  |
| 13 | infinity | 1.1618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0.00115 | -0.000143 | 0.00136 | -0.0016 | 0.000908 | -0.000246 | 2.6e-05 |
| 5 | 0 | 0.018 | -0.00331 | 0.000852 | 0.000683 | -5.05e-06 | -0.000303 | 8.39e-05 |
| 6 | 0 | -0.0114 | 0.0175 | -0.00301 | -0.000868 | 0.000187 | -3.58e-06 | 1.61e-05 |
| 7 | 0 | -0.064 | 0.0366 | -0.00899 | -0.00167 | -0.00171 | 0.00155 | -0.000318 |
| 8 | 0 | 0.0264 | -0.0266 | 0.00711 | -0.00365 | 0.000289 |  |  |
| 9 | 0 | -0.0206 | -0.00654 | -0.00822 | 0.00805 | -0.002 |  |  |
| 10 | 0 | -0.125 | -0.011 | -0.00619 | 0.0141 | -0.00463 |  |  |
| 11 | 0 | -0.0687 | -0.0326 | 0.0318 | -0.0113 | 0.00141 |  |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.66 | mm | 0.039 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.1618 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- The patent says only that the stop is between the second and the third lens. The middle of that
  space is taken.
