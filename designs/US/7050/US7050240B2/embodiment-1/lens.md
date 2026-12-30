# Zoom lens, 8 elements, 2.29 to 5.75 mm, f/0.99 to 1.47

- lens: US7050240B2/embodiment-1
- source: US7050240B2
- example: Embodiment 1, tables 1 to 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.29 to 5.75
- f_number: 0.99 to 1.47
- half_field_deg: 63.5 to 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system". It has 8 elements and 2
aspheric surfaces. The focal length is 2.29 to 5.75 mm at f/0.99 to 1.47, with a half field of 63.5
to 22.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.29 | 0.99 | 63.5 | 13.49 | 5.99 | 1 | 3.054437 |
| 2 | 5.75 | 1.47 | 22.5 | 1.97 | 1.29 | 5.7 | 3.057799 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.7091 | 0.78 | 1.834 / 37.2 | element 1 |
| 2 | 7.0789 | 0.89 | air |  |
| 3 | 9.7206 | 0.7 | 1.51633 / 64.1 | element 2 |
| 4 | 6.282 | 3.34 | air |  |
| 5 | -17.077 | 0.7 | 1.6727 / 32.1 | element 3 |
| 6 | 8.5937 | 3.04 | 1.92286 / 18.9 | element 4 |
| 7 | infinity | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 10.1803 | 4 | 1.58913 / 61.2 | element 5, asphere |
| 10 | -34.3402 | 0.17 | air | asphere |
| 11 | 15.1654 | 3.41 | 1.497 / 81.6 | element 6 |
| 12 | -25.1742 | 0.1 | air |  |
| 13 | 29.0623 | 0.7 | 1.92286 / 18.9 | element 7 |
| 14 | 7.5144 | 0.63 | air |  |
| 15 | 11.3523 | 3.51 | 1.72916 / 54.7 | element 8 |
| 16 | -17.9806 | d16 | air |  |
| 17 | infinity | 3 | 1.51633 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 9 | -1.115866 | 7.97E-05 | 1.9E-04 | -7.93E-05 | 9.81E-06 | 7.78E-07 | -1.65E-07 | -1.83E-08 | 2.37E-09 |
| 10 | -45.7790888 | 9.44E-05 | 3.76E-04 | -1.11E-04 | 1.94E-05 | 1.04E-06 | -5E-07 | 9.72E-09 | 2.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.29 | mm | 0.00916 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 5.75 | mm | 0.023 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
