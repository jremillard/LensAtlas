# Zoom lens, 16 elements, 14 to 42 mm, f/1.6

- lens: US4465342A/embodiment-2
- source: US4465342A
- example: Embodiment 2 in text.md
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
| 1 | 14 | 1.6 | 21.45 | 0.3756 | 13.8926 | 15.00993 |
| 2 | 23.8 | 1.6 | not given | 9.7145 | 9.1316 | 15.00988 |
| 3 | 42 | 1.6 | 7.45 | 15.4956 | 0.2897 | 15.00995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.537 | 7 | 1.6516 / 58.6 | element 1 |
| 2 | -35.083 | 1.1 | 1.80518 / 25.4 | element 2 |
| 3 | -78.118 | 0.2 | 1.55 / 35.4 | element 3 |
| 4 | -78.118 | d4 | air | asphere |
| 5 | 86.978 | 0.95 | 1.58913 / 61.1 | element 4 |
| 6 | 11.027 | 0.2 | 1.55 / 35.4 | element 5 |
| 7 | 11.027 | 3.71 | air | asphere |
| 8 | -15.006 | 0.95 | 1.60311 / 60.7 | element 6 |
| 9 | 22.17 | 2.55 | 1.80518 / 25.4 | element 7 |
| 10 | -639.084 | d10 | air |  |
| 11 | 15.316 | 6.4 | 1.6779 / 55.3 | element 8 |
| 12 | infinity | 0.7 | 1.7552 / 27.5 | element 9 |
| 13 | 35.412 | 0.2 | 1.55 / 35.4 | element 10 |
| 14 | 35.412 | 2.1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 22.245 | 2.06 | 1.7725 / 49.6 | element 11 |
| 17 | 272.449 | 0.2 | air |  |
| 18 | 12.239 | 2.45 | 1.7725 / 49.6 | element 12 |
| 19 | 44.295 | 0.58 | air |  |
| 20 | 56.207 | 1 | 1.80518 / 25.4 | element 13 |
| 21 | 7.896 | 3.75 | air |  |
| 22 | -9.611 | 2.13 | 1.7725 / 49.6 | element 14 |
| 23 | -11.774 | 0.2 | air |  |
| 24 | 20.943 | 2.13 | 1.7725 / 49.6 | element 15 |
| 25 | -30.546 | 0.9 | 1.80518 / 25.4 | element 16 |
| 26 | -37.331 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 5.7262E-06 | -6.315E-09 |
| 7 | 0 | -4.3571E-05 | -5.3616E-08 |
| 14 | 0 | 8.2942E-05 | 1.2728E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 23.8 | mm | 0.0952 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | Embodiment 2 in text.md |
| fg1 | focal length of the first group, surfaces 1 to 4 |  | 41.3 | mm | 0.02 | printed | Embodiment 2 in text.md |
| fg2 | focal length of the second group, surfaces 5 to 10 |  | -12.4 | mm | 0.02 | printed | Embodiment 2 in text.md |
| fg3 | focal length of the third group, surfaces 11 to 26 |  | 19.731 | mm | 0.02 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 4, 7 and 14 are aspheric thin layers of resin (index 1.55) on glass. The formula is an
  image in the text; the printed B and C are taken as the terms of the powers 4 and 6, and with them
  the rays meet at all three positions.
- Surface 15 is a plane without glass, taken as the diaphragm.
- The space d_21 is printed as 8.75. Used here: 3.75. With it the focal length of the third group is
  19.731, and the focal lengths are 14.0, 23.8 and 42.0, all as printed. With 8.75 they are 25.9 and
  14.97 to 44.9.
- The rows behind the last lens (surfaces 26 or 27) have lost their numbers in the text. They belong
  to a plane filter and are left out, so the image distance is that without it.
- The table was read by an AI from the text of the patent and traced before it was taken.
