# Zoom lens, 13 elements, 9.22 to 53.49 mm, f/1.23 to 1.65

- lens: US4934795A/embodiment-1
- source: US4934795A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.22 to 53.49
- f_number: 1.23 to 1.65
- half_field_deg: 24.38 to 4.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 9.22 to 53.49 mm at f/1.23 to 1.65, with a half field of 24.38 to 4.11
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 9.22 | 1.23 | 24.38 | 1.495 | 17.936 | 9.074 | 2.227491 |
| 2 | 22.22 | not given | not given | 13.961 | 13.544 | 1 | 2.19458 |
| 3 | 53.49 | 1.65 | 4.11 | 19.278 | 2.495 | 6.732 | 2.153346 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.9222 | 1.4 | 1.805 / 25.4 | element 1 |
| 2 | 28.471 | 9.831 | 1.516 / 64.1 | element 2 |
| 3 | -160.333 | 0.1 | air |  |
| 4 | 29.2124 | 6.186 | 1.691 / 54.8 | element 3 |
| 5 | 217.953 | d5 | air |  |
| 6 | -83.2997 | 0.9 | 1.834 / 37.3 | element 4 |
| 7 | 11.3437 | 2.697 | air |  |
| 8 | -20.9476 | 0.9 | 1.691 / 54.8 | element 5 |
| 9 | 10.1285 | 3.032 | 1.847 / 23.8 | element 6 |
| 10 | 84.206 | d10 | air |  |
| 11 | 44.8396 | 6.309 | 1.657 / 36.7 | element 7 |
| 12 | -13.653 | 0.9 | 1.847 / 23.8 | element 8 |
| 13 | -32.5751 | d13 | air |  |
| 14 | infinity | 2.8 | air | stop |
| 15 | 14.9052 | 6.3 | 1.697 / 55.5 | element 9 |
| 16 | -151.528 | 5.099 | air |  |
| 17 | -15.4663 | 0.95 | 1.785 / 26.1 | element 10, asphere |
| 18 | 13.4237 | 1.88 | air |  |
| 19 | 77.5372 | 3 | 1.691 / 54.8 | element 11 |
| 20 | -20.4114 | 0.11 | air |  |
| 21 | 19.0474 | 4.5 | 1.603 / 60.7 | element 12 |
| 22 | -26.2507 | 5 | air |  |
| 23 | infinity | 7.5 | 1.516 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | -4.077556 | -1.617108E-04 | 1.783292E-06 | -6.633698E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.22 | mm | 0.0369 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22.22 | mm | 0.0889 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 53.49 | mm | 0.214 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The equation of the aspheres is only a picture in the text. D, E, F and G are taken as the terms
  of 4th, 6th, 8th and 10th order and K as the conic constant; with this reading axis rays of the
  full aperture focus within about 0.1 mm at all three positions.
- S numbers after the diaphragm are one lower than the surface numbers here, because the diaphragm
  has a row of its own.
- The surface table is taken from the claims; in the description it is a picture (figure).
- K of the asphere is -4.077556 in the description and -4.977556 in claim 2. The first is right:
  with it the rays of the full aperture focus within 0.09 mm, with the other 0.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
