# Zoom lens, 7 elements, 4.4 to 11 mm, f/2.8 to 4.6

- lens: US6191896B1/example-1
- source: US6191896B1
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 11
- f_number: 2.8 to 4.6
- half_field_deg: 36.05 to 16.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.4 to 11 mm at f/2.8 to 4.6,
with a half field of 36.05 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 36.05 | 7.6 | 0.7 | 2.76 | 0.8 | 2.432832 |
| 2 | 7.5 | not given | not given | 2.81 | 1.69 | 1.77 | 3.12 | 2.40032 |
| 3 | 11 | 4.6 | 16.2 | 0.8 | 2.7 | 0.76 | 5.6 | 2.294519 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.996 | 1 | 1.697 / 55.5 | element 1 |
| 2 | 3.798 | 1.63 | air |  |
| 3 | 10.988 | 1.32 | 1.847 / 23.8 | element 2, asphere |
| 4 | 11.517 | d4 | air |  |
| 5 | 17.311 | 1.77 | 1.529228 / 65.7 | element 3 |
| 6 | -9.337 | 0.2 | air |  |
| 7 | 4.82 | 1.48 | 1.4949 / 69.4 | element 4 |
| 8 | 37.917 | 0.7 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -14.774 | 1 | 1.815942 / 24.6 | element 5 |
| 11 | 15.902 | d11 | air |  |
| 12 | 5.913 | 1.34 | 1.487 / 70.4 | element 6 |
| 13 | -225.564 | d13 | air | asphere |
| 14 | infinity | 3 | 1.51633 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.63361E-04 | 1.01188E-04 | -9.39305E-06 | 6.48529E-07 |
| 13 | 0 | 3.55744E-03 | 1.24089E-04 | -3.06263E-05 | 3.52594E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.03 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.044 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
