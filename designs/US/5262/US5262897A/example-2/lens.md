# Zoom lens, 10 elements, 29 to 102.5 mm, f/3.5 to 6.5

- lens: US5262897A/example-2
- source: US5262897A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 102.5
- f_number: 3.5 to 6.5
- half_field_deg: 36.7 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
1 aspheric surface. The focal length is 29 to 102.5 mm at f/3.5 to 6.5, with a half field of 36.7 to
11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 36.7 | 48.115 | 1.731 | 9.976129 |
| 2 | 54 | 4.8 | 21.8 | 18.076 | 13.503 | 12.0132 |
| 3 | 102.5 | 6.5 | 11.9 | 1.066 | 36.735 | 18.06712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.623 | 1.804 | 1.834 / 37.16 | element 1 |
| 2 | 31.2862 | 6.0002 | air |  |
| 3 | 92.9381 | 1.6164 | 1.834 / 37.16 | element 2 |
| 4 | 43.1627 | 3.0005 | air |  |
| 5 | 37.7577 | 5.3597 | 1.84666 / 23.78 | element 3 |
| 6 | 102.2288 | d6 | air |  |
| 7 | 19.9071 | 5.5011 | 1.56883 / 56.34 | element 4 |
| 8 | -65.0904 | 1.8 | 1.84666 / 23.78 | element 5 |
| 9 | -110.204 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 20.9198 | 5.5979 | 1.49782 / 66.83 | element 6, asphere |
| 12 | -23.02 | 1.5 | 1.834 / 37.16 | element 7 |
| 13 | 31.7353 | 7.0874 | air |  |
| 14 | -611.9823 | 3.0862 | 1.5927 / 35.29 | element 8 |
| 15 | -26.8949 | 9.3831 | air |  |
| 16 | -11.785 | 1 | 1.7859 / 44.18 | element 9 |
| 17 | -37.0224 | d17 | air |  |
| 18 | -1221.4696 | 6 | 1.63636 / 35.37 | element 10 |
| 19 | -56.4546 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -7.6581E-06 | -2.8641E-08 | -5.1017E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text leaves out the radius r12 of the cemented face. -23.02 mm is calculated: with this one
  number the three printed focal lengths and the three printed back focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
