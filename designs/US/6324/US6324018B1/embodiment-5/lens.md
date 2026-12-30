# Zoom lens, 16 elements, 28.958 to 241.854 mm, f/4.479 to 7.079

- lens: US6324018B1/embodiment-5
- source: US6324018B1
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.958 to 241.854
- f_number: 4.479 to 7.079
- half_field_deg: 37.5 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.958 to 241.854 mm at f/4.479 to 7.079, with a half field
of 37.5 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.958 | 4.479 | 37.5 | 0.901 | 20.216 | 12.266 | 37.77 |
| 2 | 83.654 | 5.707 | 14.05 | 20.99 | 9.476 | 4.219 | 66.612 |
| 3 | 241.854 | 7.079 | 5 | 36.428 | 1.3 | 0.9 | 104.453 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.202 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 57.723 | 8.5 | 1.48749 / 70.23 | element 2 |
| 3 | -279.696 | 0.1 | air |  |
| 4 | 41.447 | 5.15 | 1.48749 / 70.23 | element 3 |
| 5 | 126.4 | d5 | air |  |
| 6 | 74.683 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 16.003 | 5.1 | air |  |
| 8 | -90.012 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 46.922 | 0.1 | air |  |
| 10 | 28.241 | 4.2 | 1.80518 / 25.42 | element 6 |
| 11 | -25.611 | 1 | 1.788 / 47.37 | element 7 |
| 12 | 263.756 | 1.986 | air |  |
| 13 | -24.969 | 1.2 | 1.816 / 46.62 | element 8 |
| 14 | -95.756 | d14 | air |  |
| 15 | infinity | 0.65 | air |  |
| 16 | 59.475 | 3.1 | 1.497 / 81.54 | element 9 |
| 17 | -44.257 | 0.12 | air |  |
| 18 | 41.278 | 2.8 | 1.48749 / 70.23 | element 10 |
| 19 | -120.388 | 1.034 | air |  |
| 20 | -37.111 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -109.815 | d21 | air |  |
| 22 | 24.602 | 4 | 1.48749 / 70.23 | element 12, asphere |
| 23 | -293.704 | 4.356 | air |  |
| 24 | 77.929 | 1.65 | 1.7432 / 49.34 | element 13 |
| 25 | 32.839 | 1.151 | air |  |
| 26 | 59.922 | 4.2 | 1.52249 / 59.84 | element 14 |
| 27 | -97.299 | 0.15 | air |  |
| 28 | 41.175 | 4.3 | 1.53172 / 48.74 | element 15 |
| 29 | -72.73 | 1.577 | air |  |
| 30 | -28.826 | 1.5 | 1.816 / 46.62 | element 16, asphere |
| 31 | 208.761 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 4.6153E-06 | 1.3769E-08 | 7.7541E-13 | 1.1702E-13 |
| 30 | 0 | -2.0263E-05 | -4.3287E-08 | 1.0137E-11 | -9.6379E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.958 | mm | 0.116 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.77 | mm | 0.173748 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 83.654 | mm | 0.335 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 66.612 | mm | 0.501924 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 241.854 | mm | 0.967 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 104.453 | mm | 1.451124 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of surface 20 is printed as 1.74666 and taken as 1.84666 (Abbe
  number 23.78). All focal lengths and image distances then follow exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
