# Zoom lens, 8 elements, 36 to 68 mm, f/3.5 to 4.5

- lens: US4707103A/example
- source: US4707103A
- example: Numerical Example in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5 to 4.5
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a single lens reflex camera without a swinging mirror: a half prism between
the second and third group sends part of the light to the viewfinder. The last group stands still
close to the film. It has nine elements and the prism. The focal length is 36 to 68 mm at f/3.5 to
f/4.5.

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

| position | focal length | F-number | half field (deg) | d4 | d16 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31 | 17.019 | 4 | 21.00044 |
| 2 | 50 | not given | not given | 7.198 | 10.603 | 21.01563 |
| 3 | 68 | 4.5 | 17.65 | 0.514 | 19.092 | 21.04214 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -180.93 | 1.37 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 20.08 | 3.11 | air | asphere |
| 3 | 24.24 | 3.5 | 1.80518 / 25.4 | element 2 |
| 4 | 44.2 | d4 | air |  |
| 5 | 26.95 | 5 | 1.6968 / 55.5 | element 3 |
| 6 | -114.77 | 0.2 | air |  |
| 7 | 15.24 | 5.27 | 1.6516 / 58.6 | element 4 |
| 8 | 37.13 | 1.12 | air |  |
| 9 | -630.57 | 2.3 | 1.84666 / 23.9 | element 5 |
| 10 | 12.71 | 1.02 | air |  |
| 11 | 26.49 | 4 | 1.6727 / 32.1 | element 6 |
| 12 | -45.53 | 0.5 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | infinity | 7 | 1.51633 / 64.1 | half prism |
| 15 | infinity | 1 | air |  |
| 16 | infinity | d16 | air | shutter |
| 17 | -19.5 | 1.2 | 1.7725 / 49.6 | element 7 |
| 18 | 54.26 | 6 | 1.59551 / 39.2 | element 8 |
| 19 | -19.93 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.5354E-06 | 3.2245E-09 | 4.4173E-12 |
| 2 | 0 | -2.3212E-06 | -1.9659E-09 | 8.2312E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Numerical Example in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Numerical Example in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric terms A, B, C, D are those of the powers 2, 4, 6, 8; A is 0. The exponents 10^-6 of the
  terms B stand one line lower in the table.
- F-number and field are printed for the ends of the range only. The image stays in place within
  0.04 mm over the range.
- The table was read by an AI from the text of the patent and traced before it was taken.
