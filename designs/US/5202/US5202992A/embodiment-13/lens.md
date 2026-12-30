# Zoom lens, 13 elements, 6.7 to 51.17 mm, f/1.84 to 2.88

- lens: US5202992A/embodiment-13
- source: US5202992A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 51.17
- f_number: 1.84 to 2.88
- half_field_deg: 24.35 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 13 elements and 2
aspheric surfaces. The focal length is 6.7 to 51.17 mm at f/1.84 to 2.88, with a half field of 24.35
to 3.4 degrees. The table gives 3 positions.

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
| 1 | 6.7 | 1.84 | 24.35 | 0.7 | 19.4 | 6.73 | 5.87 | 2 |
| 2 | 18.22 | not given | not given | 9.88 | 10.22 | 3.75 | 8.85 | 2.00159 |
| 3 | 51.17 | 2.88 | 3.4 | 17.7 | 2.4 | 9.85 | 2.75 | 1.999646 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.794 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 23.147 | 4.1 | 1.51633 / 64.1 | element 2 |
| 3 | -52.204 | 0.2 | air |  |
| 4 | 17.888 | 2.55 | 1.62299 / 58.2 | element 3 |
| 5 | 39.611 | d5 | air |  |
| 6 | 32.209 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 8.204 | 2.8 | air |  |
| 8 | -9.802 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 9.802 | 1.8 | 1.84666 / 23.8 | element 6 |
| 10 | -384.439 | d10 | air |  |
| 11 | 12.997 | 1.6 | 1.492 / 57 | element 7, asphere |
| 12 | 12.441 | 0.6 | air |  |
| 13 | 16.5 | 1.9 | 1.6968 / 55.5 | element 8 |
| 14 | 52.179 | d14 | air |  |
| 15 | -189.706 | 1.9 | 1.7725 / 49.6 | element 9 |
| 16 | -18.112 | 0.2 | air |  |
| 17 | 18.618 | 3.1 | 1.6968 / 55.5 | element 10 |
| 18 | -13.548 | 0.8 | 1.80518 / 25.4 | element 11 |
| 19 | 45.987 | d19 | air |  |
| 20 | -20 | 1.8 | 1.492 / 57 | element 12 |
| 21 | -14.395 | 3.5 | air | asphere |
| 22 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -3.3358 | 6.5702E-05 | 0 |
| 21 | -4.4664 | -1.0191E-05 | -1.0643E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.0268 | printed | Embodiment 13 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2 | mm | 0.03 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 18.22 | mm | 0.0729 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 51.17 | mm | 0.205 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- The table was read by an AI from the text of the patent and traced before it was taken.
