# Zoom lens, 8 elements, 2.05 to 5.34 mm, f/0.99 to 1.55

- lens: US7050240B2/embodiment-2
- source: US7050240B2
- example: Embodiment 2, tables 5 to 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.05 to 5.34
- f_number: 0.99 to 1.55
- half_field_deg: 68.5 to 24.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system". It has 8 elements and 2
aspheric surfaces. The focal length is 2.05 to 5.34 mm at f/0.99 to 1.55, with a half field of 68.5
to 24.5 degrees. The table gives 2 positions.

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
| 1 | 2.05 | 0.99 | 68.5 | 13.12 | 6.04 | 1 | 3.673803 |
| 2 | 5.34 | 1.55 | 24.5 | 1.89 | 0.99 | 6.06 | 3.672855 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.5125 | 0.78 | 1.834 / 37.2 | element 1 |
| 2 | 6.3919 | 1.91 | air |  |
| 3 | 14.5281 | 0.7 | 1.51633 / 64.1 | element 2 |
| 4 | 6.4383 | 3.1 | air |  |
| 5 | -14.6156 | 0.7 | 1.6727 / 32.1 | element 3 |
| 6 | 8.6615 | 3.05 | 1.92286 / 18.9 | element 4 |
| 7 | -109.7845 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 10.2228 | 4 | 1.58913 / 61.2 | element 5, asphere |
| 10 | -33.9755 | 0.34 | air | asphere |
| 11 | 13.6815 | 3.38 | 1.497 / 81.6 | element 6 |
| 12 | -25.0959 | 0.12 | air |  |
| 13 | 30.7871 | 0.7 | 1.92286 / 18.9 | element 7 |
| 14 | 7.1704 | 0.59 | air |  |
| 15 | 10.6662 | 3.39 | 1.72916 / 54.7 | element 8 |
| 16 | -18.4172 | d16 | air |  |
| 17 | infinity | 2 | 1.51633 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 9 | -1.1159056 | 1.42E-04 | 1.76E-04 | -8.11E-05 | 1.16E-05 | 9.63E-07 | -5.53E-07 | 5.46E-08 | -1.78E-09 |
| 10 | -45.7790884 | 1.27E-04 | 3.73E-04 | -1.1E-04 | 1.97E-05 | 7.31E-07 | -6.96E-07 | 6.28E-08 | -1.25E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.05 | mm | 0.0082 | printed | Embodiment 2, tables 5 to 7 in text.md |
| f_2 | focal length | position 2 | 5.34 | mm | 0.0214 | printed | Embodiment 2, tables 5 to 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
