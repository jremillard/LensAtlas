# Zoom lens, 15 elements, 4.12 to 39.89 mm, f/1.65 to 2.32

- lens: US9851582B2/example-4
- source: US9851582B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.12 to 39.89
- f_number: 1.65 to 2.32
- half_field_deg: 35.1 to 4.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 4.12 to 39.89
mm at f/1.65 to 2.32, with a half field of 35.1 to 4.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.085 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.12 | 1.65 | 35.1 | 0.98 | 16.93 | 10.4 | 1.46 | 3.52 |
| 2 | 13.64 | 2.13 | 12 | 10.07 | 7.83 | 4.35 | 5.36 | 5.67 |
| 3 | 39.89 | 2.32 | 4.16 | 16.14 | 1.77 | 3.09 | 6.9 | 5.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.098 | 1.32 | 1.85478 / 24.8 | element 1 |
| 2 | 23.185 | 6.42 | 1.59522 / 67.7 | element 2 |
| 3 | -638.516 | 0.17 | air |  |
| 4 | 21.426 | 3.63 | 1.713 / 53.9 | element 3 |
| 5 | 73.924 | d5 | air |  |
| 6 | 320.985 | 0.6 | 1.83481 / 42.7 | element 4 |
| 7 | 6.849 | 2.76 | air |  |
| 8 | 185.189 | 0.6 | 1.79952 / 42.2 | element 5 |
| 9 | 19.814 | 1.5 | air |  |
| 10 | -17.064 | 0.6 | 1.456 / 90.3 | element 6 |
| 11 | 22.499 | 0.17 | air |  |
| 12 | 15.242 | 1.43 | 1.95906 / 17.5 | element 7 |
| 13 | 60.639 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.834 | 3.55 | 1.75501 / 51.2 | element 8, asphere |
| 16 | -30.168 | 0.72 | air | asphere |
| 17 | 143.347 | 0.71 | 1.801 / 35 | element 9 |
| 18 | 6.125 | 1.41 | air |  |
| 19 | 8.922 | 3.37 | 1.43875 / 94.9 | element 10 |
| 20 | -9.262 | 0.32 | air |  |
| 21 | -11.77 | 0.6 | 1.57956 / 53.9 | element 11 |
| 22 | 13.937 | 2.04 | air |  |
| 23 | 13.058 | 3.37 | 1.48656 / 84.5 | element 12 |
| 24 | -7.349 | 0.6 | 1.72 / 42 | element 13 |
| 25 | -14.52 | d25 | air |  |
| 26 | 13.246 | 3.35 | 1.497 / 81.5 | element 14 |
| 27 | -9.288 | 0.6 | 1.48749 / 70.2 | element 15 |
| 28 | 1687.678 | d28 | air |  |
| 29 | infinity | 1.06 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1.13742 | 1.74386E-04 | 1.2808E-06 | 1.63173E-16 |
| 16 | -8.11629 | 2.19279E-04 | -1.57913E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.12 | mm | 0.0165 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.22 | mm | 0.0209 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 35.1 deg, position 1 | 2.73 | mm | 0.0546 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.64 | mm | 0.0546 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.37 | mm | 0.0295 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 39.89 | mm | 0.16 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
