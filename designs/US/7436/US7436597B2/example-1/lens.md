# Projection lens, 13 elements, focal length 1, f/2

- lens: US7436597B2/example-1
- source: US7436597B2
- example: Table 1 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements and 4 aspheric surfaces. The focal length is 1 at f/2, with a half field of 44.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 106.349 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.556 | 1.163 | 1.491 / 57.6 | element 1, asphere |
| 2 | -24.815 | 1.164 | air | asphere |
| 3 | 14.056 | 0.382 | 1.84666 / 23.8 | element 2 |
| 4 | 6.105 | 3.266 | air |  |
| 5 | -8.749 | 0.258 | 1.713 / 53.9 | element 3 |
| 6 | 3.325 | 2.546 | 1.60342 / 38 | element 4 |
| 7 | -3.331 | 0.258 | 1.804 / 46.6 | element 5 |
| 8 | -89.812 | 14.42 | air |  |
| 9 | infinity | 2.501 | air | stop |
| 10 | 4.478 | 0.8 | 1.84666 / 23.8 | element 6 |
| 11 | 15.392 | 1.329 | air |  |
| 12 | -17.969 | 0.199 | 1.804 / 46.6 | element 7 |
| 13 | 2.902 | 1.695 | 1.497 / 81.6 | element 8 |
| 14 | -4.769 | 0.033 | air |  |
| 15 | -4.166 | 0.416 | 1.491 / 57.6 | element 9, asphere |
| 16 | -7.396 | 0.033 | air | asphere |
| 17 | 10.727 | 1.392 | 1.48749 / 70.2 | element 10 |
| 18 | -2.868 | 0.216 | 1.834 / 37.2 | element 11 |
| 19 | 5.902 | 1.373 | 1.497 / 81.6 | element 12 |
| 20 | -6.264 | 0.05 | air |  |
| 21 | 18.092 | 1.632 | 1.497 / 81.6 | element 13 |
| 22 | -4.197 | 3.919 | air |  |
| 23 | infinity | 6.185 | 1.51633 / 64.1 | glass block or cover glass |
| 24 | infinity | -0.01172869 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.762E-03 | 1.406E-02 | -2.138E-03 | -3.525E-04 | 1.373E-04 | -8.226E-06 | -1.286E-06 | 1.153E-07 | 1.018E-08 | -9.79E-10 |
| 2 | -3.798 | -6.93E-03 | 1.305E-02 | -2.017E-03 | -3.697E-05 | 1.229E-05 | -1.622E-06 | 1.759E-06 | -1.067E-07 | -5.995E-08 | 6.562E-09 |
| 15 | 0 | 0 | 1.37E-02 | 0 | -3.692E-04 | 0 | 1.971E-05 | 0 | 6.282E-06 | 0 | 0 |
| 16 | 0 | 0 | 1.347E-02 | 0 | -2.296E-04 | 0 | 2.431E-06 | 0 | 9.676E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives half fields of 44.4 to 44.7 degrees and F-numbers of 2.00 to 2.01 for all five
  examples together; used are 44.5 degrees and 2.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
