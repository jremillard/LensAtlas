# Zoom lens, 13 elements, 9.27 to 52.8 mm, f/1.44 to 1.98

- lens: US5202992A/embodiment-8
- source: US5202992A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 52.8
- f_number: 1.44 to 1.98
- half_field_deg: 24.6 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 13 elements and 2
aspheric surfaces. The focal length is 9.27 to 52.8 mm at f/1.44 to 1.98, with a half field of 24.6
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 1.44 | 24.6 | 1.1 | 25.6 | 16.529 | 2.185 | 4.78 |
| 2 | 19.5 | not given | not given | 14 | 12.7 | 14.429 | 4.3 | 4.782476 |
| 3 | 52.8 | 1.98 | 4.2 | 25.7 | 1 | 16.55 | 2.1692 | 4.780926 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.93 | 1.1 | 1.80518 / 25.4 | element 1 |
| 2 | 37.243 | 5.3 | 1.51633 / 61.4 | element 2 |
| 3 | -81.993 | 0.2 | air |  |
| 4 | 29.427 | 3 | 1.60311 / 60.7 | element 3 |
| 5 | 85.743 | d5 | air |  |
| 6 | 48.485 | 0.7 | 1.713 / 49.6 | element 4 |
| 7 | 11.768 | 3.7 | air |  |
| 8 | -15.35 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | 17.516 | 2.2 | 1.84666 / 23.9 | element 6 |
| 10 | -137.397 | d10 | air |  |
| 11 | 64.443 | 3.6 | 1.6968 / 55.5 | element 7 |
| 12 | -20.969 | 1.3 | air |  |
| 13 | -15.144 | 1.5 | 1.583 / 30 | element 8 |
| 14 | -30.549 | d14 | air |  |
| 15 | -87.027 | 1.4 | 1.583 / 30 | element 9 |
| 16 | 17.154 | 0.5 | air |  |
| 17 | 18.594 | 5.5 | 1.48749 / 70.2 | element 10 |
| 18 | -19.521 | 0.2 | air |  |
| 19 | 19.881 | 4 | 1.492 / 57 | element 11, asphere |
| 20 | -58.26 | d20 | air |  |
| 21 | -40 | 2 | 1.583 / 30 | element 12, asphere |
| 22 | -42.928 | 6.7 | air |  |
| 23 | infinity | 6.2 | 1.51633 / 61.4 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 19 | -0.758103 |
| 21 | -1.69524 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.78 | mm | 0.03 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 19.5 | mm | 0.078 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 52.8 | mm | 0.211 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- The variable spaces are printed as c = 8.029, 5.929, 8.050 and d = 1.185, 3.300, 11.692. Used
  here: c + 8.5, d + 1, and 1.1692 for 11.692. Only with these all three focal lengths (9.27, 19.50,
  52.80) and the back focal length 4.78 follow from the table. The sister embodiment 4 has c =
  16.527 and d = 2.000.
- The radius of surface 22 is printed as 42.928. Used here: -42.928; the printed focal length of the
  last lens, -1344.01, needs it.
- The last two surfaces are numbered 21 and 23 in the table; they are 23 and 24.
- The table was read by an AI from the text of the patent and traced before it was taken.
