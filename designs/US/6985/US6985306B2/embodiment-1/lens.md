# Camera lens, 4 elements, 5.2 mm, f/2.8

- lens: US6985306B2/embodiment-1
- source: US6985306B2
- example: Embodiment 1, tables 1 to 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.8
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Photographing lens". It has 4 elements and
4 aspheric surfaces. The focal length is 5.2 mm at f/2.8, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | infinity | 0.2 | air |  |
| 3 | 4.29 | 1.5 | 1.8061 / 40.7 | element 1 |
| 4 | -3.548 | 0.77 | 1.80518 / 25.5 | element 2 |
| 5 | 19.226 | 1.1 | air |  |
| 6 | -2.503 | 1.25 | 1.50914 / 56.4 | element 3, asphere |
| 7 | -2.293 | 0.2 | air | asphere |
| 8 | 3.547 | 1.24 | 1.50914 / 56.4 | element 4, asphere |
| 9 | 3.85 | 0.5 | air | asphere |
| 10 | infinity | 1 | 1.5168 / 64.2 | plate |
| 11 | infinity | 0.587 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -6.1445864 | -3.773895E-02 | 2.167207E-03 | -1.712381E-04 | -3.739809E-06 | 1.238883E-07 |
| 7 | -0.9787771 | -1.629791E-02 | -2.108944E-04 | 1.949735E-04 | -1.372312E-05 | -3.778208E-07 |
| 8 | -14.401424 | -5.056292E-03 | -2.657496E-03 | -6.058138E-04 | 2.292696E-06 | 3.666578E-07 |
| 9 | -7.0183648 | -2.321751E-04 | -3.355581E-03 | -5.973249E-05 | 1.220479E-05 | 1.313222E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.0208 | printed | Embodiment 1, tables 1 to 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.587 | mm | 0.03 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic number of surface 6 is printed as -0.51445864; -5.1445864 is used (the decimal point
  moved by one place; embodiment 2 has -5.1406894): the light spot on the axis falls from 38 to 3
  micrometers.
- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
