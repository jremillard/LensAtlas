# Zoom lens, 12 elements, 1 to 8 mm, f/1.65 to 1.66

- lens: US5963378A/example-3
- source: US5963378A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 8
- f_number: 1.65 to 1.66
- half_field_deg: 28.5 to 3.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 1 to 8 mm at f/1.65 to 1.66, with a half field of 28.5 to 3.9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a shortest focal length of 1.
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.5 | 0.17 | 5.29 | 2.25 | 0.68 | 0.2377229 |
| 2 | 4.29 | not given | not given | 4.1 | 1.36 | 1.9 | 1.03 | 0.2384085 |
| 3 | 8 | 1.66 | 3.9 | 5.2 | 0.25 | 2.25 | 0.68 | 0.2413889 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.761 | 0.31 | 1.805181 / 25.4 | element 1 |
| 2 | 5.256 | 0.92 | 1.603112 / 60.7 | element 2 |
| 3 | 57.424 | 0.03 | air |  |
| 4 | 5.401 | 0.56 | 1.696797 / 55.5 | element 3 |
| 5 | 14.08 | d5 | air |  |
| 6 | 6.645 | 0.15 | 1.882997 / 40.8 | element 4 |
| 7 | 1.421 | 0.59 | air |  |
| 8 | -7.409 | 0.14 | 1.696797 / 55.5 | element 5 |
| 9 | 3.189 | 0.17 | air |  |
| 10 | 2.673 | 0.42 | 1.846659 / 23.8 | element 6 |
| 11 | 19.595 | d11 | air |  |
| 12 | infinity | 0.25 | air | stop |
| 13 | 16.35 | 0.15 | 1.804 / 46.6 | element 7 |
| 14 | 1.864 | 0.64 | 1.60342 / 38 | element 8 |
| 15 | -5.938 | d15 | air | asphere |
| 16 | -90.332 | 0.42 | 1.48749 / 70.2 | element 9 |
| 17 | -4.286 | 0.03 | air |  |
| 18 | 8.585 | 0.17 | 1.805181 / 25.4 | element 10 |
| 19 | 2.707 | 0.58 | 1.48749 / 70.2 | element 11 |
| 20 | -19.125 | 0.03 | air |  |
| 21 | 3.893 | 0.54 | 1.48749 / 70.2 | element 12 |
| 22 | -5.134 | d22 | air |  |
| 23 | infinity | 0.42 | 1.51633 / 64.2 | filter and prism block |
| 24 | infinity | 3.39 | 1.60342 / 38 | filter and prism block |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.480199 | 1.00274E-03 | -9.99663E-04 | -1.09035E-04 | 1.94716E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 4.29 | mm | 0.018 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 8 | mm | 0.032 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the space in front of the last moving group is printed for the middle position. The space
  behind it is calculated: the group moves towards the front by the same amount.
- Misprint corrected: D18 is printed as 1.17 and taken as 0.17 (0.15 in the other examples); then
  all focal lengths follow within 0.3 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
