# Zoom lens, 13 elements, 11.3 to 64.41 mm, f/1.4 to 2

- lens: US4712883A/example-2
- source: US4712883A
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 64.41
- f_number: 1.4 to 2
- half_field_deg: 25.95 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus zoom lens". It has 13 elements and
3 aspheric surfaces. The focal length is 11.3 to 64.41 mm at f/1.4 to 2, with a half field of 25.95
to 4.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.3 | 1.4 | 25.95 | 2.93 | 13.63 | 15.94 | 2 | 9.847831 |
| 2 | 41.56 | not given | not given | 28.23 | 4.9 | 6.37 | 11.53 | 9.850154 |
| 3 | 64.41 | 2 | 4.9 | 32.62 | 1.1 | 2.33 | 15.61 | 9.854813 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1315.397 | 2.5 | 1.5835 / 29.8 | element 1, asphere |
| 2 | 38.73 | 0.53 | air |  |
| 3 | 41.132 | 7.55 | 1.4903 / 57.9 | element 2 |
| 4 | -75.526 | 0.15 | air |  |
| 5 | 32.78 | 3.78 | 1.60311 / 60.7 | element 3 |
| 6 | 81.782 | d6 | air |  |
| 7 | 196.595 | 1.2 | 1.7725 / 49.6 | element 4 |
| 8 | 17.06 | 4.88 | air |  |
| 9 | -18.03 | 1 | 1.6968 / 55.5 | element 5 |
| 10 | 38.724 | 2.28 | 1.84666 / 23.9 | element 6 |
| 11 | -65.655 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 52.234 | 3.63 | 1.4903 / 57.9 | element 7, asphere |
| 14 | -47.733 | 0.15 | air | asphere |
| 15 | 27.741 | 5.36 | 1.60311 / 60.7 | element 8 |
| 16 | -32.583 | 0.15 | air |  |
| 17 | 462.462 | 1 | 1.5835 / 29.8 | element 9 |
| 18 | 24.819 | d18 | air |  |
| 19 | 14.309 | 5.07 | 1.62299 / 58.2 | element 10 |
| 20 | 37.46 | 2.43 | air |  |
| 21 | 1783.876 | 2 | 1.84666 / 23.9 | element 11 |
| 22 | 12.141 | 5.09 | air |  |
| 23 | -1426.705 | 3.86 | 1.6968 / 55.5 | element 12 |
| 24 | -35.149 | 0.2 | air |  |
| 25 | 21.612 | 2.48 | 1.7725 / 49.6 | element 13 |
| 26 | -149.796 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.29E-07 | -4.95E-10 | 3.43E-12 | -4.85E-15 |
| 13 | 0 | -2.61E-05 | -2.03E-08 | -9.06E-11 | 2.77E-12 |
| 14 | 0 | 7.51E-06 | -4.05E-08 | 8.11E-10 | 3.7E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.0452 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 41.56 | mm | 0.166 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 64.41 | mm | 0.258 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Signs changed: the patent text prints the aspheric terms of surfaces 13 and 14 with the opposite
  sign (B = +0.261E-4 for R13 and -0.751E-5 for R14). As printed the light from the axis misses the
  common point by more than 2 mm; with all signs of these two surfaces turned around it is sharp at
  both ends of the zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
