# Zoom lens, 17 elements, 29 to 290 mm, f/3.5 to 6.3

- lens: US6690519B2/table-6
- source: US6690519B2
- example: Embodiment 6 (Table 6) in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 290
- f_number: 3.5 to 6.3
- half_field_deg: 37.9 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "High-magnification zoom lens system". It has 17
elements and 2 aspheric surfaces. The focal length is 29 to 290 mm at f/3.5 to 6.3, with a half
field of 37.9 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d25 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 37.9 | 1.65 | 23.81 | 3.88 | 8.74 | 40.83492 |
| 2 | 85.01 | 5.5 | 13.8 | 27.73 | 11.81 | 4.86 | 3.33 | 79.14055 |
| 3 | 290 | 6.3 | 4.1 | 62.41 | 2 | 5.08 | 1.72 | 94.12977 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.929 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 74.565 | 1.58 | air |  |
| 3 | 76.288 | 7.83 | 1.497 / 81.6 | element 2 |
| 4 | -1540.221 | 0.2 | air |  |
| 5 | 69.789 | 6.64 | 1.5924 / 68.3 | element 3 |
| 6 | 331.278 | d6 | air |  |
| 7 | 971.756 | 0.45 | 1.527 / 43.7 | element 4, asphere |
| 8 | 971.756 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 20.067 | 5.7 | air |  |
| 10 | -78.398 | 0.9 | 1.804 / 46.6 | element 6 |
| 11 | 66.921 | 0.1 | air |  |
| 12 | 31.935 | 5.05 | 1.84666 / 23.8 | element 7 |
| 13 | -61.396 | 2.81 | air |  |
| 14 | -27.179 | 0.9 | 1.83481 / 42.7 | element 8 |
| 15 | 42.221 | 0 | air |  |
| 16 | 42.221 | 2.46 | 1.80518 / 25.4 | element 9 |
| 17 | 255.886 | d17 | air |  |
| 18 | infinity | 0.5 | air | stop |
| 19 | 22.677 | 5.25 | 1.497 / 81.6 | element 10 |
| 20 | -77.66 | 0.13 | air |  |
| 21 | 48.465 | 2.92 | 1.48749 / 70.2 | element 11 |
| 22 | -502.332 | 0.1 | air |  |
| 23 | 29.958 | 5.13 | 1.51633 / 64.1 | element 12 |
| 24 | -27.943 | 0.9 | 1.80518 / 25.4 | element 13 |
| 25 | 154.378 | d25 | air |  |
| 26 | -32.254 | 3 | 1.80518 / 25.4 | element 14 |
| 27 | -15.039 | 0.9 | 1.804 / 46.6 | element 15 |
| 28 | -178.526 | d28 | air |  |
| 29 | 42.962 | 3.6 | 1.58913 / 61.2 | element 16 |
| 30 | -57.412 | 1.03 | air | asphere |
| 31 | -130.394 | 0.9 | 1.83481 / 42.7 | element 17 |
| 32 | 90.699 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -1 | 6.0871E-06 | -7.4293E-09 | 2.1207E-11 |
| 30 | -1 | 3.6092E-05 | 8.0903E-09 | 2.4403E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 6 (Table 6) in text.md |
| f_2 | focal length | position 2 | 85.01 | mm | 0.34 | printed | Embodiment 6 (Table 6) in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | Embodiment 6 (Table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 22 is printed as -29.958. It is taken as 29.958: only so do all three focal lengths follow,
  within 0.07 %.
- The printed back focal lengths (39.08, 75.61, 90.63 mm) do not belong to this table: the focus
  lies at 40.84, 79.14 and 94.13 mm. They are exactly those printed for Embodiment 5, so they were
  copied by mistake. The travel of the last two groups, from the printed ratio 0.869 in Table 7,
  agrees with the calculated ones (0.868). The calculated values stand in the zoom table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
