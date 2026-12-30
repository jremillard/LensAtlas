# Zoom lens, 16 elements, 14 to 42 mm, f/1.6

- lens: US4465342A/embodiment-4
- source: US4465342A
- example: Embodiment 4 in text.md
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d26 |
|---|---|---|---|---|---|---|
| 1 | 14 | 1.6 | 21.45 | 0.4211 | 14.1436 | 13.90098 |
| 2 | 23.8 | 1.6 | not given | 9.7599 | 9.3826 | 13.90115 |
| 3 | 42 | 1.6 | 7.45 | 15.5411 | 0.5408 | 13.90156 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.605 | 7 | 1.6516 / 58.6 | element 1 |
| 2 | -37.417 | 1.1 | 1.80518 / 25.4 | element 2 |
| 3 | -84.986 | 0.2 | 1.55 / 35.4 | element 3 |
| 4 | -84.986 | d4 | air | asphere |
| 5 | 232.307 | 0.95 | 1.58913 / 61.1 | element 4 |
| 6 | 11.166 | 0.2 | 1.55 / 35.4 | element 5 |
| 7 | 11.166 | 3.71 | air | asphere |
| 8 | -14.707 | 0.95 | 1.51633 / 64.1 | element 6 |
| 9 | 26.337 | 2.55 | 1.80518 / 25.4 | element 7 |
| 10 | 454.289 | d10 | air |  |
| 11 | 15.673 | 6.4 | 1.6779 / 55.3 | element 8 |
| 12 | infinity | 0.7 | 1.7552 / 27.5 | element 9 |
| 13 | 33.906 | 0.2 | 1.55 / 35.4 | element 10 |
| 14 | 33.906 | 2.1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 22.363 | 2.27 | 1.7725 / 49.6 | element 11 |
| 17 | -162.335 | 0.2 | air |  |
| 18 | 10.637 | 2.4 | 1.7725 / 49.6 | element 12 |
| 19 | 21.095 | 1.03 | air |  |
| 20 | 81.335 | 1 | 1.80518 / 25.4 | element 13 |
| 21 | 7.977 | 3.2 | air |  |
| 22 | -11.541 | 2.13 | 1.7725 / 49.6 | element 14 |
| 23 | -12.572 | 0.2 | air |  |
| 24 | 20.38 | 1.8 | 1.7725 / 49.6 | element 15 |
| 25 | -46.017 | 0.9 | 1.80518 / 25.4 | element 16 |
| 26 | -55.834 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 5.778E-06 | -6.4871E-09 |
| 7 | 0 | -4.9441E-05 | -1.9997E-07 |
| 14 | 0 | 7.237E-05 | 6.9633E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 23.8 | mm | 0.0952 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | Embodiment 4 in text.md |
| fg1 | focal length of the first group, surfaces 1 to 4 |  | 41.3 | mm | 0.02 | printed | Embodiment 4 in text.md |
| fg2 | focal length of the second group, surfaces 5 to 10 |  | -12.42 | mm | 0.02 | printed | Embodiment 4 in text.md |
| fg3 | focal length of the third group, surfaces 11 to 26 |  | 19.002 | mm | 0.02 | printed | Embodiment 4 in text.md |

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
