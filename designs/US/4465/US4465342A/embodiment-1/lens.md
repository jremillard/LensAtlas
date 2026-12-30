# Zoom lens, 16 elements, 14 to 42 mm, f/1.6

- lens: US4465342A/embodiment-1
- source: US4465342A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 16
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

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements and 3 aspheric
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d27 |
|---|---|---|---|---|---|---|
| 1 | 14 | 1.6 | 21.45 | 1.0813 | 14.1973 | 7.425226 |
| 2 | 23.8 | 1.6 | not given | 10.4363 | 9.4436 | 7.425211 |
| 3 | 42 | 1.6 | 7.45 | 16.2275 | 0.6152 | 7.425189 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.995 | 7.5 | 1.6516 / 58.6 | element 1 |
| 2 | -38.08 | 1.1 | 1.84666 / 23.9 | element 2 |
| 3 | -83.906 | 0.21 | 1.55 / 35.4 | element 3 |
| 4 | -64.422 | d4 | air | asphere |
| 5 | 554.895 | 0.9 | 1.7725 / 49.6 | element 4 |
| 6 | 16.443 | 0.15 | 1.55 / 35.4 | element 5 |
| 7 | 14.022 | 3 | air | asphere |
| 8 | -15.88 | 0.9 | 1.834 / 37.2 | element 6 |
| 9 | 15.133 | 3.1 | 1.84666 / 23.9 | element 7 |
| 10 | -38.761 | d10 | air |  |
| 11 | 14.451 | 6.3 | 1.6779 / 55.3 | element 8 |
| 12 | infinity | 0.7 | 1.80518 / 25.4 | element 9 |
| 13 | 23.866 | 0.1 | 1.55 / 35.4 | element 10 |
| 14 | 34.188 | 2.1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 19.47 | 2.31 | 1.7725 / 49.6 | element 11 |
| 17 | 161.22 | 0.2 | air |  |
| 18 | 12.732 | 2.41 | 1.7725 / 49.6 | element 12 |
| 19 | 101.08 | 1.34 | air |  |
| 20 | 23.965 | 1 | 1.80518 / 25.4 | element 13 |
| 21 | 6.322 | 2.39 | air |  |
| 22 | 66.027 | 1 | 1.834 / 37.2 | element 14 |
| 23 | 14.141 | 0.42 | air |  |
| 24 | 11.452 | 2.11 | 1.8061 / 40.9 | element 15 |
| 25 | -54.035 | 1 | air |  |
| 26 | infinity | 5.5 | 1.51633 / 64.1 | element 16 |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 6.6604E-06 | -6.9316E-09 |
| 7 | 0 | -3.6866E-05 | 1.5269E-08 |
| 14 | 0 | 1.3721E-04 | 5.791E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 23.8 | mm | 0.0952 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | Embodiment 1 in text.md |
| fg1 | focal length of the first group, surfaces 1 to 4 |  | 41.04 | mm | 0.02 | printed | Embodiment 1 in text.md |
| fg2 | focal length of the second group, surfaces 5 to 10 |  | -12.421 | mm | 0.02 | printed | Embodiment 1 in text.md |
| fg3 | focal length of the third group, surfaces 11 to 25 |  | 16.653 | mm | 0.02 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 4, 7 and 14 are aspheric thin layers of resin (index 1.55) on glass. The formula is an
  image in the text; the printed B and C are taken as the terms of the powers 4 and 6, and with them
  the rays meet at all three positions.
- Surface 15 is a plane without glass, taken as the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
