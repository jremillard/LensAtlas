# Zoom lens, 13 elements, 7.2 to 41.18 mm, f/1.84 to 2.4

- lens: US5202992A/embodiment-9
- source: US5202992A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 41.18
- f_number: 1.84 to 2.4
- half_field_deg: 22.85 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 13 elements and 2
aspheric surfaces. The focal length is 7.2 to 41.18 mm at f/1.84 to 2.4, with a half field of 22.85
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
| 1 | 7.2 | 1.84 | 22.85 | 0.7 | 17.2 | 4.84 | 4.41 | 2.05 |
| 2 | 17.6 | not given | not given | 8.97 | 8.93 | 3.39 | 5.86 | 2.056108 |
| 3 | 41.18 | 2.4 | 4.2 | 15.47 | 2.43 | 7.34 | 1.91 | 1.968598 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.965 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 23.553 | 3.9 | 1.58913 / 61.2 | element 2 |
| 3 | -58.127 | 0.2 | air |  |
| 4 | 17.97 | 2.6 | 1.62299 / 58.2 | element 3 |
| 5 | 44.82 | d5 | air |  |
| 6 | 24.851 | 0.65 | 1.713 / 53.9 | element 4 |
| 7 | 7.816 | 2.5 | air |  |
| 8 | -10.397 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 10.409 | 1.7 | 1.84666 / 23.8 | element 6 |
| 10 | 228.942 | d10 | air |  |
| 11 | 9.295 | 2.2 | 1.6968 / 55.5 | element 7 |
| 12 | 14.546 | 0.5 | air |  |
| 13 | 20.219 | 1.6 | 1.492 / 57 | element 8 |
| 14 | 20.076 | d14 | air | asphere |
| 15 | 29.002 | 1.8 | 1.7725 / 49.6 | element 9 |
| 16 | -99.26 | 0.2 | air |  |
| 17 | 20.583 | 0.8 | 1.84666 / 23.8 | element 10 |
| 18 | 7.335 | 3.4 | 1.713 / 53.9 | element 11 |
| 19 | -50.007 | d19 | air |  |
| 20 | -20 | 1.8 | 1.492 / 57 | element 12 |
| 21 | -17.36 | 1.7 | air | asphere |
| 22 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 7.5126 | 2.0172E-04 | 1.0229E-06 | 0 |
| 21 | 1.9266 | 1.9815E-04 | -2.4663E-06 | -4.8691E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.0288 | printed | Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.05 | mm | 0.03 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 17.6 | mm | 0.0704 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 41.18 | mm | 0.165 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- The table was read by an AI from the text of the patent and traced before it was taken.
