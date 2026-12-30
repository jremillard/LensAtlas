# Zoom lens, 13 elements, 7.2 to 41.12 mm, f/1.84 to 2.4

- lens: US5202992A/embodiment-12
- source: US5202992A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 41.12
- f_number: 1.84 to 2.4
- half_field_deg: 22.8 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 13 elements and 2
aspheric surfaces. The focal length is 7.2 to 41.12 mm at f/1.84 to 2.4, with a half field of 22.8
to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 1.84 | 22.8 | 0.7 | 17.2 | 4.84 | 4.41 | 2.05 |
| 2 | 17.62 | not given | not given | 8.97 | 8.93 | 3.39 | 5.86 | 2.071023 |
| 3 | 41.12 | 2.4 | 4.2 | 15.47 | 2.43 | 7.34 | 1.91 | 1.956044 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.888 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 23.09 | 3.9 | 1.58913 / 61.2 | element 2 |
| 3 | -59.729 | 0.2 | air |  |
| 4 | 17.243 | 2.6 | 1.62299 / 58.2 | element 3 |
| 5 | 37.681 | d5 | air |  |
| 6 | 21.287 | 0.65 | 1.713 / 53.9 | element 4 |
| 7 | 7.613 | 2.5 | air |  |
| 8 | -10.358 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 10.065 | 1.7 | 1.84666 / 23.8 | element 6 |
| 10 | 133.379 | d10 | air |  |
| 11 | 10.049 | 2.2 | 1.6968 / 55.5 | element 7 |
| 12 | 17.081 | 0.5 | air |  |
| 13 | 21.7 | 1.6 | 1.492 / 57 | element 8 |
| 14 | 22.813 | d14 | air | asphere |
| 15 | 30.13 | 1.8 | 1.7725 / 49.6 | element 9 |
| 16 | -35.941 | 0.2 | air |  |
| 17 | 25.325 | 0.8 | 1.84666 / 23.8 | element 10 |
| 18 | 7.607 | 3.4 | 1.713 / 53.9 | element 11 |
| 19 | -134.57 | d19 | air |  |
| 20 | -7.136 | 1.8 | 1.492 / 57 | element 12 |
| 21 | -6.403 | 1.7 | air | asphere |
| 22 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 8.2075 | 2.0181E-04 | 1.0027E-06 | 0 |
| 21 | -0.49388 | 1.3384E-04 | -2.5956E-06 | -4.8691E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.0288 | printed | Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.05 | mm | 0.03 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 17.62 | mm | 0.0705 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 41.12 | mm | 0.164 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- The table was read by an AI from the text of the patent and traced before it was taken.
