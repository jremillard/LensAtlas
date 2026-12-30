# Zoom lens, 12 elements, 9.22 to 53.5 mm, f/1.23 to 1.68

- lens: US4934795A/embodiment-3
- source: US4934795A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.22 to 53.5
- f_number: 1.23 to 1.68
- half_field_deg: 24.38 to 4.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 9.22 to 53.5 mm at f/1.23 to 1.68, with a half field of 24.38 to 4.11
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.22 | 1.23 | 24.38 | 1.495 | 18.187 | 9.457 | 4.369844 |
| 2 | 22.21 | not given | not given | 13.848 | 14.291 | 1 | 4.348526 |
| 3 | 53.5 | 1.68 | 4.11 | 19.476 | 2.495 | 7.169 | 4.331459 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.171 | 0.9 | 1.805 / 25.4 | element 1 |
| 2 | 31.071 | 8.103 | 1.516 / 64.1 | element 2 |
| 3 | -81.8223 | 0.1 | air |  |
| 4 | 26.7278 | 4.921 | 1.691 / 54.8 | element 3 |
| 5 | 123.327 | d5 | air |  |
| 6 | -432.666 | 0.9 | 1.72 / 50.3 | element 4 |
| 7 | 11.0422 | 3.529 | air |  |
| 8 | -15.8709 | 0.9 | 1.691 / 54.8 | element 5 |
| 9 | 12.0957 | 2.792 | 1.847 / 23.8 | element 6 |
| 10 | 96.1403 | d10 | air |  |
| 11 | 53.3691 | 3 | 1.589 / 61 | element 7, asphere |
| 12 | -53.7465 | d12 | air |  |
| 13 | infinity | 2.8 | air | stop |
| 14 | 15.9201 | 8 | 1.697 / 55.5 | element 8 |
| 15 | -63.489 | 2.95 | air |  |
| 16 | -17.253 | 1.5 | 1.785 / 26.1 | element 9, asphere |
| 17 | 15.9256 | 1.916 | air |  |
| 18 | 56.9972 | 4.5 | 1.691 / 54.8 | element 10 |
| 19 | -19.5166 | 1 | air |  |
| 20 | 24.5863 | 5.6 | 1.607 / 56.8 | element 11 |
| 21 | -49.7539 | 5 | air |  |
| 22 | infinity | 7.5 | 1.516 / 64.1 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -9.375534 | 0 | 0 | 0 |
| 16 | -4.077556 | -1.066331E-04 | 9.030583E-07 | -2.32188E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.22 | mm | 0.0369 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The equation of the aspheres is only a picture in the text. D, E, F and G are taken as the terms
  of 4th, 6th, 8th and 10th order and K as the conic constant; with this reading axis rays of the
  full aperture focus within about 0.1 mm at all three positions.
- S numbers after the diaphragm are one lower than the surface numbers here, because the diaphragm
  has a row of its own.
- The surface table is taken from the claims; in the description it is a picture (figure).
- The table was read by an AI from the text of the patent and traced before it was taken.
