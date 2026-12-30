# Projection lens, 9 elements, 8.81 mm, f/2.38

- lens: US7460307B2/table-1
- source: US7460307B2
- example: Table 1 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.81
- f_number: 2.38
- half_field_deg: 45.35
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Panasonic for a projector. The rows run from the screen side to the display. It
has 9 elements and 4 aspheric surfaces. The focal length is 8.81 mm at f/2.38, with a half field of
45.35 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 640 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.964 | 3 | 1.60311 / 60.7 | element 1 |
| 2 | 25.777 | 12.98 | air |  |
| 3 | 162.101 | 6 | 1.525 / 56 | element 2, asphere |
| 4 | 17.042 | 69.57 | air | asphere |
| 5 | 30.144 | 2.48 | 1.72825 / 28.3 | element 3 |
| 6 | 310.077 | 1.7 | air |  |
| 7 | infinity | 13.18 | air | stop |
| 8 | -32.453 | 3 | 1.525 / 56 | element 4, asphere |
| 9 | -48.377 | 2.54 | air | asphere |
| 10 | -40.687 | 1 | 1.8045 / 39.6 | element 5 |
| 11 | 48.157 | 5.35 | 1.497 / 81.6 | element 6 |
| 12 | -21.053 | 0.2 | air |  |
| 13 | -122.495 | 1.2 | 1.80518 / 25.5 | element 7 |
| 14 | 42.646 | 6.25 | 1.497 / 81.6 | element 8 |
| 15 | -36.059 | 0.2 | air |  |
| 16 | 87.503 | 7.4 | 1.497 / 81.6 | element 9 |
| 17 | -25.669 | 0.9 | air |  |
| 18 | infinity | 30 | 1.51633 / 64.1 | glass block or cover glass |
| 19 | infinity | 9.100808 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 33.0106 | 5.30775E-06 | -1.59846E-08 | 1.59763E-11 | -9.85691E-15 |
| 4 | -1.3367 | 1.13664E-05 | -2.96646E-08 | -1.48589E-11 | 3.04707E-14 |
| 8 | -9.9633 | 3.17019E-06 | 1.0717E-08 | -7.32532E-10 | 6.05546E-12 |
| 9 | -44.1454 | 4.2009E-05 | 1.98716E-07 | -6.57898E-10 | -2.18831E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.81 | mm | 0.0352 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the ten indices one below the other, lens by lens, and not beside their surfaces.
  Read this way the focal length is 8.81 as printed. Stop: the plane surface 7, as told in the text.
- Aspheric terms of surface 4: the text prints powers of ten without minus signs (10^5, 10^8, 10^11,
  10^14). They are taken as negative, as in table 2.
- Term A6 is printed with plus for surfaces 3 and 4 (1.59846, 2.96646); used is minus, as in table
  2. All sixteen choices of sign were traced: only this one is sharp over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
