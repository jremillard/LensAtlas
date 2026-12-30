# Projection lens, 13 elements, focal length 1, f/2

- lens: US7436597B2/example-3
- source: US7436597B2
- example: Table 5 in text.md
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

- Object at a distance of 118.639 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.287 | 1.173 | 1.491 / 57.6 | element 1, asphere |
| 2 | -12.924 | 0.734 | air | asphere |
| 3 | 12.861 | 0.421 | 1.84666 / 23.8 | element 2 |
| 4 | 5.199 | 3.657 | air |  |
| 5 | -27.476 | 0.261 | 1.713 / 53.9 | element 3 |
| 6 | 3.085 | 2.817 | 1.6398 / 34.5 | element 4 |
| 7 | -3.855 | 1.341 | 1.804 / 46.6 | element 5 |
| 8 | 10.984 | 13.033 | air |  |
| 9 | infinity | 2.857 | air | stop |
| 10 | 4.669 | 0.778 | 1.84666 / 23.8 | element 6 |
| 11 | 16.985 | 1.312 | air |  |
| 12 | -21.473 | 0.209 | 1.804 / 46.6 | element 7 |
| 13 | 3.074 | 1.567 | 1.497 / 81.6 | element 8 |
| 14 | -6.264 | 0.05 | air |  |
| 15 | -4.865 | 0.419 | 1.491 / 57.6 | element 9, asphere |
| 16 | -9.129 | 0.05 | air | asphere |
| 17 | 7.528 | 1.505 | 1.48749 / 70.2 | element 10 |
| 18 | -3.035 | 0.221 | 1.834 / 37.2 | element 11 |
| 19 | 5.517 | 1.347 | 1.497 / 81.6 | element 12 |
| 20 | -6.913 | 0.067 | air |  |
| 21 | 13.121 | 1.641 | 1.497 / 81.6 | element 13 |
| 22 | -4.527 | 3.853 | air |  |
| 23 | infinity | 6.393 | 1.51633 / 64.1 | glass block or cover glass |
| 24 | infinity | -0.0009906175 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -8.307E-03 | 1.372E-02 | -1.951E-03 | -3.768E-04 | 1.29E-04 | -7.302E-06 | -1.144E-06 | 1.08E-07 | 8.532E-09 | -1.044E-09 | -8.385E-12 | 1.154E-12 | 2.195E-13 | 2.674E-14 | -1.359E-15 | -6.387E-16 | -6.797E-17 | 1.136E-17 |
| 2 | -3.798 | -1.034E-02 | 1.431E-02 | -2.43E-03 | -3.022E-05 | 1.611E-05 | -1.134E-06 | 1.657E-06 | -1.002E-07 | -5.531E-08 | 6.039E-09 | 7.933E-12 | 2.907E-12 | 5.258E-14 | -8.524E-14 | -1.304E-14 | -2.302E-15 | 2.496E-16 | 6.851E-18 |
| 15 | 0 | 0 | 1.68E-02 | 0 | -9.675E-04 | 0 | 4.256E-05 | 0 | 5.471E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 1.594E-02 | 0 | -7.266E-04 | 0 | 7.16E-06 | 0 | 7.384E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives half fields of 44.4 to 44.7 degrees and F-numbers of 2.00 to 2.01 for all five
  examples together; used are 44.5 degrees and 2.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
