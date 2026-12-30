# Zoom lens, 13 elements, 9.27 to 52.74 mm, f/1.44 to 1.98

- lens: US5202992A/embodiment-4
- source: US5202992A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 52.74
- f_number: 1.44 to 1.98
- half_field_deg: 24.6 to 4.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 13 elements and 2
aspheric surfaces. The focal length is 9.27 to 52.74 mm at f/1.44 to 1.98, with a half field of 24.6
to 4.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 1.44 | 24.6 | 1.1 | 25.6 | 16.527 | 2 | 4.78 |
| 2 | 19.54 | not given | not given | 14 | 12.7 | 14.287 | 4.24 | 4.775356 |
| 3 | 52.74 | 1.98 | 4.25 | 25.7 | 1 | 16.527 | 2 | 4.77826 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.91 | 1.1 | 1.80518 / 25.4 | element 1 |
| 2 | 37.435 | 5.3 | 1.51633 / 61.4 | element 2 |
| 3 | -83.892 | 0.2 | air |  |
| 4 | 29.791 | 3 | 1.60311 / 60.7 | element 3 |
| 5 | 89.158 | d5 | air |  |
| 6 | 50 | 0.7 | 1.713 / 49.6 | element 4 |
| 7 | 11.9 | 3.7 | air |  |
| 8 | -15.467 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | 17.625 | 2.2 | 1.84666 / 23.9 | element 6 |
| 10 | -147.259 | d10 | air |  |
| 11 | 62.009 | 3.6 | 1.6968 / 55.5 | element 7 |
| 12 | -20.512 | 1.3 | air |  |
| 13 | -15.057 | 1.5 | 1.583 / 30 | element 8 |
| 14 | -32.146 | d14 | air |  |
| 15 | -83.553 | 1.4 | 1.583 / 30 | element 9 |
| 16 | 17.329 | 0.5 | air |  |
| 17 | 18.73 | 5.5 | 1.48749 / 70.2 | element 10 |
| 18 | -19.298 | 0.2 | air |  |
| 19 | 19.71 | 4 | 1.492 / 57 | element 11, asphere |
| 20 | -72.807 | d20 | air |  |
| 21 | -40 | 2 | 1.583 / 30 | element 12, asphere |
| 22 | -38.124 | 6.89 | air |  |
| 23 | infinity | 6.2 | 1.51633 / 61.4 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 19 | -0.670206 |
| 21 | 0.205496 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.78 | mm | 0.03 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 19.54 | mm | 0.0782 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 52.74 | mm | 0.211 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- The table was read by an AI from the text of the patent and traced before it was taken.
