# Zoom lens, 11 elements, 9.22 to 53.49 mm, f/1.43 to 1.85

- lens: US4934795A/embodiment-4
- source: US4934795A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.22 to 53.49
- f_number: 1.43 to 1.85
- half_field_deg: 24.38 to 4.11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 9.22 to 53.49 mm at f/1.43 to 1.85, with a half field of 24.38 to 4.11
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 9.22 | 1.43 | 24.38 | 1.495 | 14.509 | 9.92 | 7.081959 |
| 2 | 22.21 | not given | not given | 13.133 | 11.179 | 1.612 | 7.046286 |
| 3 | 53.49 | 1.85 | 4.11 | 18.214 | 2.495 | 5.215 | 7.035051 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.1671 | 0.9 | 1.805 / 25.4 | element 1 |
| 2 | 29.1023 | 8.043 | 1.516 / 64.1 | element 2 |
| 3 | -69.6248 | 0.1 | air |  |
| 4 | 23.3625 | 4.693 | 1.691 / 54.8 | element 3 |
| 5 | 81.4355 | d5 | air |  |
| 6 | 377.836 | 0.9 | 1.72 / 50.3 | element 4 |
| 7 | 9.60466 | 3.011 | air |  |
| 8 | -12.8277 | 0.9 | 1.691 / 54.8 | element 5 |
| 9 | 11.0925 | 2.411 | 1.847 / 23.8 | element 6 |
| 10 | 68.6848 | d10 | air |  |
| 11 | 30.8609 | 3 | 1.516 / 64.1 | element 7, asphere |
| 12 | -33.9288 | d12 | air |  |
| 13 | infinity | 9.517 | air | stop |
| 14 | 19.3913 | 9.558 | 1.806 / 40.9 | element 8 |
| 15 | -21.816 | 0.635 | air |  |
| 16 | -15.009 | 0.9 | 1.847 / 23.8 | element 9, asphere |
| 17 | 13.7192 | 1.227 | air |  |
| 18 | 20.2903 | 5.548 | 1.806 / 40.9 | element 10 |
| 19 | -17.6929 | 5 | air |  |
| 20 | infinity | 7.5 | 1.516 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -5.84099 | 0 | 0 | 0 | 0 |
| 16 | -0.757062 | -5.318318E-05 | 7.207075E-07 | -2.140706E-09 | 3.281086E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.22 | mm | 0.0369 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 53.49 | mm | 0.214 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The equation of the aspheres is only a picture in the text. D, E, F and G are taken as the terms
  of 4th, 6th, 8th and 10th order and K as the conic constant; with this reading axis rays of the
  full aperture focus within about 0.1 mm at all three positions.
- S numbers after the diaphragm are one lower than the surface numbers here, because the diaphragm
  has a row of its own.
- The surface table is taken from the claims; in the description it is a picture (figure).
- Claim 5 prints "F = -5.84099" and no K for surface S11; the description prints F = 0 and K =
  -5.84099, which is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
