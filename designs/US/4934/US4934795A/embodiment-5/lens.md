# Zoom lens, 12 elements, 9.22 to 53.48 mm, f/1.43 to 1.85

- lens: US4934795A/embodiment-5
- source: US4934795A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.22 to 53.48
- f_number: 1.43 to 1.85
- half_field_deg: 24.38 to 4.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 9.22 to 53.48 mm at f/1.43 to 1.85, with a half field of 24.38 to 4.11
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
| 1 | 9.22 | 1.43 | 24.38 | 1.495 | 15.932 | 10.069 | 3.212071 |
| 2 | 22.2 | not given | not given | 13.816 | 12.465 | 1.215 | 3.195125 |
| 3 | 53.48 | 1.85 | 4.11 | 19.413 | 2.495 | 5.588 | 3.147549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.3724 | 0.9 | 1.805 / 25.4 | element 1 |
| 2 | 26.7134 | 6.909 | 1.516 / 64.1 | element 2 |
| 3 | -339.941 | 0.1 | air |  |
| 4 | 26.3356 | 4.855 | 1.691 / 54.8 | element 3 |
| 5 | 137.475 | d5 | air |  |
| 6 | -247.601 | 0.9 | 1.492 / 57.4 | element 4 |
| 7 | 7.2938 | 3.519 | air | asphere |
| 8 | -11.8136 | 0.9 | 1.516 / 64.1 | element 5 |
| 9 | 8.37217 | 2.989 | 1.59 / 30.9 | element 6 |
| 10 | 70.8975 | d10 | air |  |
| 11 | 63.1187 | 3 | 1.492 / 57.4 | element 7 |
| 12 | -28.8454 | d12 | air |  |
| 13 | infinity | 3.431 | air | stop |
| 14 | 13.4946 | 9.964 | 1.516 / 64.1 | element 8 |
| 15 | -19.2823 | 1 | air |  |
| 16 | -12.658 | 3.172 | 1.59 / 30.9 | element 9, asphere |
| 17 | 10.9714 | 1.112 | air |  |
| 18 | 14.3087 | 6.007 | 1.492 / 57.4 | element 10 |
| 19 | -20.0016 | 0.5 | air |  |
| 20 | 21.5406 | 4.5 | 1.492 / 57.4 | element 11 |
| 21 | -81.722 | 5 | air |  |
| 22 | infinity | 7.5 | 1.516 / 64.1 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.009556 | -8.069293E-05 | -1.065725E-06 | 0 | 0 |
| 16 | -1.549277 | -1.171127E-04 | 1.41382E-06 | -1.26009E-08 | 9.930528E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.22 | mm | 0.0369 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 22.2 | mm | 0.0888 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 53.48 | mm | 0.214 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The equation of the aspheres is only a picture in the text. D, E, F and G are taken as the terms
  of 4th, 6th, 8th and 10th order and K as the conic constant; with this reading axis rays of the
  full aperture focus within about 0.1 mm at all three positions.
- S numbers after the diaphragm are one lower than the surface numbers here, because the diaphragm
  has a row of its own.
- The surface table is taken from the claims; in the description it is a picture (figure).
- Claim 6 prints F of surface S15 without the power of ten; the description gives -0.1260090E-7.
- The table was read by an AI from the text of the patent and traced before it was taken.
