# Zoom lens, 10 elements, 38.9 to 152 mm, f/4.569 to 13.157

- lens: US6327100B1/example-27
- source: US6327100B1
- example: Example 27 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 152
- f_number: 4.569 to 13.157
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 6
aspheric surfaces. The focal length is 38.9 to 152 mm at f/4.569 to 13.157. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d6 | d8 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.569 | 2.08386 | 1.64992 | 3.05008 | 9 | 7.04 |
| 2 | 76.14 | 7.332 | 7.31022 | 1.77703 | 2.8813 | 3.99218 | 26.015 |
| 3 | 152 | 13.157 | 10.29067 | 1.83163 | 2.89011 | 0.73309 | 63.796 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.9882 | 0.45 | 1.788 / 47.37 | element 1 |
| 2 | -44.9958 | 0.1025 | air |  |
| 3 | 14.4174 | 2.8003 | 1.497 / 81.54 | element 2, asphere |
| 4 | -27.6222 | 0.077 | air |  |
| 5 | -25.9905 | 0.77 | 1.801 / 34.97 | element 3 |
| 6 | -37.5232 | d6 | air |  |
| 7 | -654.146 | 0.9 | 1.788 / 47.37 | element 4, asphere |
| 8 | 13.2682 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 15.4357 | 1.6 | 1.84666 / 23.78 | element 5, asphere |
| 11 | -4837 | d11 | air |  |
| 12 | 38.722 | 1.1 | 1.80518 / 25.42 | element 6 |
| 13 | 9.6623 | 4.8575 | 1.497 / 81.54 | element 7 |
| 14 | -12.3131 | d14 | air | asphere |
| 15 | -9.9433 | 1.1186 | 1.788 / 47.37 | element 8, asphere |
| 16 | -256.9877 | 0.1815 | air |  |
| 17 | -144.9281 | 5.4395 | 1.84666 / 23.78 | element 9 |
| 18 | -16.3931 | 0.5003 | air | asphere |
| 19 | -15.3585 | 1.4148 | 1.788 / 47.37 | element 10 |
| 20 | -157.6784 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.9526E-05 | -1.4626E-07 | 1.259E-09 | -1.3293E-11 |
| 7 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | -4.1413E-05 | 7.1824E-07 | -4.907E-08 | 9.3592E-10 |
| 14 | 0 | 2.8041E-05 | -1.8088E-06 | 5.2892E-08 | -1.1802E-09 |
| 15 | 0 | 1.6762E-04 | 3.4046E-08 | 1.2657E-09 | 3.6134E-11 |
| 18 | 0 | 1.5852E-05 | -1.6358E-07 | 8.9669E-10 | -1.0195E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | Example 27 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.04 | mm | 0.2334 | printed | Example 27 in text.md |
| f_2 | focal length | position 2 | 76.14 | mm | 0.305 | printed | Example 27 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.015 | mm | 0.45684 | printed | Example 27 in text.md |
| f_3 | focal length | position 3 | 152 | mm | 0.608 | printed | Example 27 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 63.796 | mm | 0.912 | printed | Example 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 11 is -4837, the text has -4.837. Only this value gives
  the printed focal lengths and back focus at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
