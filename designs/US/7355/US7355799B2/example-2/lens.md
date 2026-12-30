# Projection lens, 13 elements, focal length 1, f/2.5

- lens: US7355799B2/example-2
- source: US7355799B2
- example: Table 4 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements and 4 aspheric surfaces. The focal length is 1 at f/2.5, with a half field of 43.3
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 81.8724 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.091 | 0.9959 | 1.491 / 57.6 | element 1, asphere |
| 2 | -6.5821 | 0.7978 | air | asphere |
| 3 | 27.7521 | 0.2988 | 1.80517 / 25.4 | element 2 |
| 4 | 3.3337 | 2.7599 | air |  |
| 5 | -12.0344 | 0.249 | 1.804 / 46.6 | element 3 |
| 6 | 2.622 | 1.8151 | 1.64769 / 33.8 | element 4 |
| 7 | -2.4694 | 0.249 | 1.6779 / 55.3 | element 5 |
| 8 | 17.9516 | 5.79 | air |  |
| 9 | infinity | 1.4939 | air |  |
| 10 | infinity | 0.9618 | air | stop |
| 11 | 3.7471 | 0.5177 | 1.84665 / 23.8 | element 6 |
| 12 | 21.0862 | 1.2037 | air |  |
| 13 | -9.6146 | 0.1618 | 1.804 / 46.6 | element 7 |
| 14 | 2.4561 | 0.9152 | 1.497 / 81.6 | element 8 |
| 15 | -4.6058 | 0.0584 | air |  |
| 16 | -6.4691 | 0.3785 | 1.491 / 57.6 | element 9, asphere |
| 17 | -12.1238 | 0.0249 | air | asphere |
| 18 | 7.6396 | 1.1041 | 1.497 / 81.6 | element 10 |
| 19 | -2.0514 | 0.1681 | 1.834 / 37.2 | element 11 |
| 20 | 5.125 | 1.1679 | 1.497 / 81.6 | element 12 |
| 21 | -3.9486 | 0.025 | air |  |
| 22 | 12.2053 | 1.1992 | 1.48749 / 70.2 | element 13 |
| 23 | -3.586 | 3.2746 | air |  |
| 24 | infinity | 1.4939 | 1.835 / 43 | glass block or cover glass |
| 25 | infinity | 3.5231 | 1.5168 / 64.2 | glass block or cover glass |
| 26 | infinity | 0.001184314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4873E-02 | 1.0694E-02 | -2.6547E-03 | -2.1133E-04 | 1.8337E-04 | -1.7529E-05 | -2.3034E-06 | 3.7216E-07 | 3.0633E-09 |
| 2 | -0.8864 | 1.8763E-02 | 6.654E-03 | -1.9959E-03 | 6.1157E-05 | 1.4541E-05 | -3.5051E-06 | 1.8022E-06 | -2.0381E-07 | -3.1761E-09 |
| 16 | 0 | 0 | 1.3509E-02 | 0 | 4.4179E-05 | 0 | 3.1645E-04 | 0 | 5.5439E-05 | 0 |
| 17 | 0 | 0 | 1.3788E-02 | 0 | 2.6242E-05 | 0 | -1.6683E-05 | 0 | 7.3269E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- Surface 9 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
