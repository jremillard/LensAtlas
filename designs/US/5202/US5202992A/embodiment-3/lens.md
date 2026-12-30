# Zoom lens, 12 elements, 8.8 to 49.98 mm, f/2 to 2.6

- lens: US5202992A/embodiment-3
- source: US5202992A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.8 to 49.98
- f_number: 2 to 2.6
- half_field_deg: 27.33 to 4.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 12 elements and 2
aspheric surfaces. The focal length is 8.8 to 49.98 mm at f/2 to 2.6, with a half field of 27.33 to
4.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.8 | 2 | 27.33 | 1.035 | 17.5 | 7.014 | 9.2 | 1.8 |
| 2 | 27.07 | not given | not given | 11.36 | 7.175 | 6.209 | 10.005 | 1.795127 |
| 3 | 49.98 | 2.6 | 4.63 | 15.81 | 2.725 | 12.229 | 3.985 | 1.798371 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.672 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 23.949 | 4.3 | 1.51633 / 64.1 | element 2 |
| 3 | -67.117 | 0.2 | air |  |
| 4 | 17.947 | 3.1 | 1.62299 / 58.2 | element 3 |
| 5 | 60.033 | d5 | air |  |
| 6 | 29.558 | 0.7 | 1.72 / 43.7 | element 4 |
| 7 | 7.85 | 2.8 | air |  |
| 8 | -10.41 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | 12.386 | 1.8 | 1.84666 / 23.9 | element 6 |
| 10 | -98.185 | d10 | air |  |
| 11 | 21.07 | 1.8 | 1.6968 / 55.5 | element 7, asphere |
| 12 | 219.381 | d12 | air |  |
| 13 | 90.216 | 1.7 | 1.62299 / 58.2 | element 8 |
| 14 | -33.26 | 0.2 | air |  |
| 15 | 36.082 | 0.95 | 1.84666 / 23.9 | element 9 |
| 16 | 11.158 | 3.8 | 1.6968 / 55.5 | element 10 |
| 17 | -35.044 | d17 | air |  |
| 18 | -50 | 0.8 | 1.583 / 30 | element 11, asphere |
| 19 | -46.872 | 2 | air |  |
| 20 | infinity | 4.73 | 1.51633 / 64.1 | element 12 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.30254 | -5.2583E-05 | 7.6184E-08 | -5.39289E-09 | 1.23222E-10 |
| 18 | 3.82172 | -4.80343E-05 | 1.81638E-07 | -7.15364E-09 | 4.83428E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.8 | mm | 0.0352 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.8 | mm | 0.03 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 27.07 | mm | 0.108 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 49.98 | mm | 0.2 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- The table was read by an AI from the text of the patent and traced before it was taken.
