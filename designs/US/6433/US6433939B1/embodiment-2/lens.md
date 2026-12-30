# Zoom lens, 9 elements, 29 to 125 mm, f/3.8 to 13.5

- lens: US6433939B1/embodiment-2
- source: US6433939B1
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 125
- f_number: 3.8 to 13.5
- half_field_deg: 36.1 to 9.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 29 to 125 mm at f/3.8 to 13.5, with a half
field of 36.1 to 9.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.75 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.8 | 36.1 | 2.29 | 13.31 | 8.28 |
| 2 | 50 | 6 | 22.9 | 9.67 | 7.32 | 26.78 |
| 3 | 125 | 13.5 | 9.7 | 23.15 | 1.89 | 86.97 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.762 | 1.5 | 1.846 / 23.8 | element 1 |
| 2 | -146.939 | 0.1 | air |  |
| 3 | 224.927 | 2.44 | 1.60043 / 46.4 | element 2 |
| 4 | -54.517 | d4 | air |  |
| 5 | -18.589 | 1.72 | 1.83481 / 42.7 | element 3 |
| 6 | 13.719 | 4.69 | 1.80704 / 25.4 | element 4 |
| 7 | -98.032 | 0.35 | air |  |
| 8 | 20.155 | 4.22 | 1.48749 / 70.2 | element 5 |
| 9 | -11.215 | 2 | 1.84666 / 23.8 | element 6 |
| 10 | -59.552 | 1.19 | air |  |
| 11 | 51.75 | 2.83 | 1.73077 / 40.5 | element 7 |
| 12 | -16.95 | d12 | air | asphere |
| 13 | -68.02 | 2.89 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -24.034 | 3.79 | air |  |
| 15 | -11.133 | 1.4 | 1.69 / 56.3 | element 9 |
| 16 | 131.238 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 5.762E-05 | -7.034E-08 | 1.383E-09 |
| 13 | 0 | 5.441E-05 | -4.473E-08 | 2.819E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.28 | mm | 0.174 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.78 | mm | 0.3 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 125 | mm | 0.5 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 86.97 | mm | 0.75 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 2 is printed as 1.10 and taken as 0.10. The focal
  lengths and the back focus then follow at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
