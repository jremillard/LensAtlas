# Zoom lens, 4 elements, 36.2 to 101.51 mm, f/4.1 to 8.8

- lens: US5274504A/example-1
- source: US5274504A
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.51
- f_number: 4.1 to 8.8
- half_field_deg: 30.85 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 4 elements and 3 aspheric
surfaces. The focal length is 36.2 to 101.51 mm at f/4.1 to 8.8, with a half field of 30.85 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | 30.85 | 9.75 | 18.31 | 6.020993 |
| 2 | 64.14 | not given | not given | 9.59 | 7.87 | 32.85219 |
| 3 | 101.51 | 8.8 | 12.05 | 8.76 | 2.96 | 68.21208 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.72 | 1.5 | 1.84666 / 23.9 | element 1, asphere |
| 2 | 17.25 | d2 | air |  |
| 3 | 483.39 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -13.35 | 1 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | -47.25 | 3 | 1.59551 / 39.2 | element 3 |
| 7 | -22.47 | 4.11 | air | asphere |
| 8 | -15.42 | 1.7 | 1.7725 / 49.6 | element 4 |
| 9 | 949.56 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.67E-05 | -2.25E-07 | -3.93E-09 | 0 |
| 4 | 0 | 2.18E-05 | -9.52E-08 | 0 | 0 |
| 7 | 0 | -2.73E-05 | 1.55E-07 | -2.24E-09 | -7.24E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 64.14 | mm | 0.257 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 101.51 | mm | 0.406 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- The table prints R1 = 20.12. All three focal lengths are then 6 to 13 % too short. With 20.72, one
  digit changed, they follow within 0.1 %, and the printed ratio F1/FW = -4.2 (condition 2) follows
  too; 20.72 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
