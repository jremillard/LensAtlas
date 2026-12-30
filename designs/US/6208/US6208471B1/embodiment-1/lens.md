# Zoom lens, 10 elements, 46.6 to 77.2 mm, f/3.3 to 5.6

- lens: US6208471B1/embodiment-1
- source: US6208471B1
- example: Embodiment 1, table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.6 to 77.2
- f_number: 3.3 to 5.6
- half_field_deg: 36.2 to 24.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 46.6 to 77.2 mm at f/3.3 to 5.6, with a half
field of 36.2 to 24.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 46.6 | 3.3 | 36.2 | 13.36 | 18.53 |
| 2 | 55 | 3.9 | 32.1 | 8.98 | 29.47 |
| 3 | 77.2 | 5.6 | 24.3 | 2 | 58.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.74 | 2 | 1.73868 / 54.4 | element 1 |
| 2 | 18.772 | 7.22 | air |  |
| 3 | 500 | 2.6 | 1.49 / 69.8 | element 2 |
| 4 | -170 | 0.61 | air |  |
| 5 | 62.869 | 3.6 | 1.56696 / 41.6 | element 3 |
| 6 | 109.928 | 7.71 | air |  |
| 7 | 19.579 | 3.2 | 1.6204 / 43.7 | element 4 |
| 8 | 27.438 | 10.46 | air |  |
| 9 | 36.724 | 4.12 | 1.51633 / 64.1 | element 5 |
| 10 | -32.458 | 1.4 | 1.80518 / 25.4 | element 6 |
| 11 | 1184.906 | 1 | air |  |
| 12 | -331.025 | 2.2 | 1.73077 / 40.5 | element 7 |
| 13 | -31.207 | 1.2 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | -104.024 | 3.6 | 1.61584 / 36.6 | element 8 |
| 16 | -30.487 | 3.07 | air |  |
| 17 | -40.798 | 1.6 | 1.78 / 51.9 | element 9 |
| 18 | -196.213 | 4.52 | air |  |
| 19 | -22.218 | 2 | 1.7725 / 49.6 | element 10 |
| 20 | -78.521 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 1.594E-05 | 1.684E-08 | 1.003E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.6 | mm | 0.186 | printed | Embodiment 1, table 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 18.53 | mm | 0.2796 | printed | Embodiment 1, table 1, in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 1, table 1, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.47 | mm | 0.33 | printed | Embodiment 1, table 1, in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | Embodiment 1, table 1, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.39 | mm | 0.4632 | printed | Embodiment 1, table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
