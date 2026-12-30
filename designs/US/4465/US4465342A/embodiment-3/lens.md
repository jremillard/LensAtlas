# Zoom lens, 15 elements, 14 to 42 mm, f/1.6

- lens: US4465342A/embodiment-3
- source: US4465342A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: 1.6
- half_field_deg: 21.45 to 7.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and 3 aspheric
surfaces. The focal length is 14 to 42 mm at f/1.6, with a half field of 21.45 to 7.45 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 14 | 1.6 | 21.45 | 1.0615 | 14.1372 | 10.71162 |
| 2 | 23.8 | 1.6 | not given | 10.4003 | 9.3762 | 10.71163 |
| 3 | 42 | 1.6 | 7.45 | 16.1815 | 0.5343 | 10.7117 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.369 | 7.7 | 1.60311 / 60.7 | element 1 |
| 2 | -34.454 | 1.1 | 1.80518 / 25.4 | element 2 |
| 3 | -56.378 | 0.2 | 1.55 / 35.4 | element 3 |
| 4 | -56.378 | d4 | air | asphere |
| 5 | 136.612 | 0.95 | 1.7725 / 49.6 | element 4 |
| 6 | 13.859 | 0.2 | 1.55 / 35.4 | element 5 |
| 7 | 13.859 | 3 | air | asphere |
| 8 | -16.081 | 0.95 | 1.6779 / 55.3 | element 6 |
| 9 | 25.989 | 2 | 1.80518 / 25.4 | element 7 |
| 10 | -87.934 | d10 | air |  |
| 11 | 14.184 | 6.4 | 1.6779 / 55.3 | element 8 |
| 12 | infinity | 0.7 | 1.7552 / 27.5 | element 9 |
| 13 | 33.558 | 0.2 | 1.55 / 35.4 | element 10 |
| 14 | 33.558 | 2.1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 25.026 | 1.36 | 1.7725 / 49.6 | element 11 |
| 17 | 33.089 | 0.2 | air |  |
| 18 | 9.493 | 2.8 | 1.7725 / 49.6 | element 12 |
| 19 | 21.496 | 2.7 | air |  |
| 20 | 50.493 | 1 | 1.84666 / 23.9 | element 13 |
| 21 | 7.127 | 1.79 | air |  |
| 22 | 28.822 | 2.13 | 1.7725 / 49.6 | element 14 |
| 23 | -33.548 | 0.2 | air |  |
| 24 | 9.128 | 2.8 | 1.7725 / 49.6 | element 15 |
| 25 | 12.628 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 7.6578E-06 | -7.4899E-09 |
| 7 | 0 | -4.3082E-05 | 2.0589E-07 |
| 14 | 0 | 1.0318E-04 | 3.5192E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 23.8 | mm | 0.0952 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | Embodiment 3 in text.md |
| fg1 | focal length of the first group, surfaces 1 to 4 |  | 41.3 | mm | 0.02 | printed | Embodiment 3 in text.md |
| fg2 | focal length of the second group, surfaces 5 to 10 |  | -12.42 | mm | 0.02 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 4, 7 and 14 are aspheric thin layers of resin (index 1.55) on glass. The formula is an
  image in the text; the printed B and C are taken as the terms of the powers 4 and 6, and with them
  the rays meet at all three positions.
- Surface 15 is a plane without glass, taken as the diaphragm.
- The rows behind the last lens (surfaces 26 or 27) have lost their numbers in the text. They belong
  to a plane filter and are left out, so the image distance is that without it.
- The table was read by an AI from the text of the patent and traced before it was taken.
