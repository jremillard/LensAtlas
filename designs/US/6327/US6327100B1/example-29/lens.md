# Zoom lens, 11 elements, 38.9 to 197.989 mm, f/4.81 to 15.35

- lens: US6327100B1/example-29
- source: US6327100B1
- example: Example 29, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 197.989
- f_number: 4.81 to 15.35
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 9
aspheric surfaces. The focal length is 38.9 to 197.989 mm at f/4.81 to 15.35. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d10 | d13 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.813 | not given | 1.27 | 2 | 0.9 | 2.26608 | 0.22344 | 10.29365 | 7.143364 |
| 2 | 70.571 | 8.164 | not given | 2.3918 | 1.63 | 2.82481 | 0.93066 | 0.18592 | 7.90848 | 27.102206 |
| 3 | 197.989 | 15.348 | not given | 0.77 | 19.04448 | 0.88 | 12.52134 | 0.29355 | 0.55 | 52.826172 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.7102 | 1.05 | 1.58144 / 40.75 | element 1 |
| 2 | 23.2731 | d2 | air |  |
| 3 | -245.7686 | 2.05 | 1.497 / 81.54 | element 2, asphere |
| 4 | -11.3525 | 0.5 | 1.801 / 34.97 | element 3 |
| 5 | -24.9633 | d5 | air | asphere |
| 6 | -17.1245 | 0.9 | 1.7725 / 49.6 | element 4, asphere |
| 7 | -90.7512 | d7 | air |  |
| 8 | infinity | 0.6 | air | stop |
| 9 | 42.481 | 1.45 | 1.69895 / 30.13 | element 5, asphere |
| 10 | -20.6455 | d10 | air |  |
| 11 | -24.6802 | 0.65 | 1.788 / 47.37 | element 6 |
| 12 | 10.6701 | 2.25 | 1.497 / 81.54 | element 7 |
| 13 | -20.8102 | d13 | air | asphere |
| 14 | 33.2817 | 4.1 | 1.497 / 81.54 | element 8 |
| 15 | -11.316 | d15 | air | asphere |
| 16 | -11.1044 | 0.73 | 1.7725 / 49.6 | element 9, asphere |
| 17 | 72.1298 | 0.05 | air |  |
| 18 | 94.5956 | 3.45 | 1.72151 / 29.23 | element 10 |
| 19 | -22.0046 | 3.77 | air | asphere |
| 20 | -11.1347 | 0.55 | 1.788 / 47.37 | element 11, asphere |
| 21 | -34 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.9968E-05 | -3.0993E-07 | 6.5332E-09 | -6.2392E-11 |
| 5 | 0 | -5.3087E-05 | -2.4946E-07 | 5.0351E-09 | -4.8011E-11 |
| 6 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 9 | 0 | -2.7634E-05 | 6.0064E-08 | 8.913E-09 | -2.0494E-10 |
| 13 | 0 | 8.3664E-05 | 2.9972E-06 | -3.5771E-08 | 2.0351E-09 |
| 15 | 0 | -1.3598E-05 | -1.8198E-06 | 1.279E-08 | -4.6464E-10 |
| 16 | 0 | 2.5559E-04 | 8.428E-07 | -2.2033E-08 | 2.2846E-10 |
| 19 | 0 | 2.6201E-06 | 7.3539E-07 | -1.8396E-08 | 8.7036E-11 |
| 20 | 0 | -4.9362E-05 | 2.2412E-07 | -6.3289E-09 | -8.7032E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 29 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.144 | mm | 0.0286 | printed | lens table of Example 29 in text.md |
| f_2 | focal length | position 2 | 70.571 | mm | 0.282 | printed | lens table of Example 29 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.105 | mm | 0.108 | printed | lens table of Example 29 in text.md |
| f_3 | focal length | position 3 | 197.989 | mm | 0.792 | printed | lens table of Example 29 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.833 | mm | 0.211 | printed | lens table of Example 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 5, A8. The table gives 5.0351E-08, and this file uses 5.0351E-09
  (another power of ten). Of all changes of one number it makes the picture sharpest: the light on
  the axis comes to no focus with the printed number, and over the field the blur is about 26 times
  smaller.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
