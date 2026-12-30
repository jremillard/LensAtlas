# Projection lens, 13 elements, focal length 1, f/2.5

- lens: US7355799B2/example-3
- source: US7355799B2
- example: Table 7 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements and 4 aspheric surfaces. The focal length is 1 at f/2.5, with a half field of 43.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 81.2078 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6869 | 1.491 / 57.6 | element 1, asphere |
| 2 | 10.3637 | 1.9606 | air | asphere |
| 3 | 9.1302 | 0.2997 | 1.80517 / 25.4 | element 2 |
| 4 | 3.1861 | 2.196 | air |  |
| 5 | -14.5376 | 0.2497 | 1.804 / 46.6 | element 3 |
| 6 | 2.6853 | 1.5198 | 1.6398 / 34.5 | element 4 |
| 7 | -2.4484 | 0.2497 | 1.804 / 46.6 | element 5 |
| 8 | 89.952 | 5.9937 | air |  |
| 9 | infinity | 1.0614 | air |  |
| 10 | infinity | 1.4162 | air | stop |
| 11 | 3.2518 | 0.4864 | 1.84665 / 23.8 | element 6 |
| 12 | 14.327 | 1 | air |  |
| 13 | -6.5955 | 0.1623 | 1.804 / 46.6 | element 7 |
| 14 | 2.5515 | 1.0306 | 1.497 / 81.6 | element 8 |
| 15 | -3.2642 | 0.025 | air |  |
| 16 | -4.8716 | 0.3744 | 1.491 / 57.6 | element 9, asphere |
| 17 | -12.1605 | 0.1217 | air | asphere |
| 18 | 7.1632 | 1.1537 | 1.497 / 81.6 | element 10 |
| 19 | -1.982 | 0.1686 | 1.834 / 37.2 | element 11 |
| 20 | 4.3375 | 0.9838 | 1.51633 / 64.1 | element 12 |
| 21 | -4.6111 | 0.0625 | air |  |
| 22 | 10.1796 | 1.1474 | 1.497 / 81.6 | element 13 |
| 23 | -3.4273 | 3.2803 | air |  |
| 24 | infinity | 1.4984 | 1.835 / 43 | glass block or cover glass |
| 25 | infinity | 3.5338 | 1.5168 / 64.2 | glass block or cover glass |
| 26 | infinity | 0.001243218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.9977E-07 | 1.0935E-02 | -2.4634E-03 | -2.7147E-04 | 1.713E-04 | -1.3388E-05 | -1.9929E-06 | 2.3634E-07 | 6.6699E-09 |
| 2 | -1.1079 | 3.3301E-03 | 7.8639E-03 | -2.0224E-03 | 1.5458E-05 | 2.1341E-05 | -3.5084E-06 | 1.8556E-06 | -1.9641E-07 | -8.9998E-09 |
| 16 | 0 | 0 | 1.4662E-02 | 0 | 2.1671E-04 | 0 | 1.9053E-04 | 0 | 9.5129E-05 | 0 |
| 17 | 0 | 0 | 1.5981E-02 | 0 | -6.0264E-05 | 0 | 6.5092E-05 | 0 | 6.6905E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- Surface 9 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
