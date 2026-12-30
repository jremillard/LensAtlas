# Zoom lens, 6 elements, 39 to 102 mm, f/4.5 to 11

- lens: US5930052A/embodiment-1
- source: US5930052A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 4.5 to 11
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 6
elements and 2 aspheric surfaces. The focal length is 39 to 102 mm at f/4.5 to 11, with a half field
of 28.3 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39 | 4.5 | 28.3 | 11.41 | 9.93 |
| 2 | 70 | 7.8 | 17.1 | 4.57 | 38.37 |
| 3 | 102 | 11 | 12 | 1.87 | 67.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.05 | 2.8 | 1.69895 / 30.1 | element 1 |
| 2 | -28.36 | 0.73 | air |  |
| 3 | 24.461 | 1.8 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 24.801 | 3.81 | air |  |
| 5 | 48.539 | 4 | 1.48749 / 70.2 | element 3 |
| 6 | -8.96 | 1.6 | 1.60342 / 38 | element 4 |
| 7 | -13.25 | 1.3 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -42.906 | 3.03 | 1.58547 / 29.9 | element 5, asphere |
| 10 | -21.366 | 4.06 | air |  |
| 11 | -10.075 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | -45.694 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.43E-05 | -5.87E-07 | 0 |
| 9 | 0 | 6.1E-05 | 3.98E-07 | 3.18E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.93 | mm | 2.5 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38.37 | mm | 2.5 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 67.73 | mm | 2.5 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A6 of surface 3 is -0.587E-06, the text of the patent has +0.587E-06.
  Embodiment 4 has the same surface terms with the minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
