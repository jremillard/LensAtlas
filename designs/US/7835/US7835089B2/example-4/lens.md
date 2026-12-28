# Zoom lens, 12 elements, 5.152 to 24.237 mm, f/4.11 to 6.11

- lens: US7835089B2/example-4
- source: US7835089B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.152 to 24.237
- f_number: 4.11 to 6.11
- half_field_deg: 40.13 to 11.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus having the same, and
manufacturing method". It has 12 elements and 5 aspheric surfaces. The focal length is 5.152 to
24.237 mm at f/4.11 to 6.11, with a half field of 40.13 to 11.72 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15199 | 4.10656 | 40.12682 | 0.5 | 9.13656 | 8.87526 | 1 | 6.11479 | 0.599494 |
| 2 | 10.14959 | 4.47665 | 20.00748 | 5.31289 | 4.32368 | 5.78781 | 2.33169 | 7.87054 | 0.599003 |
| 3 | 24.23671 | 6.1149 | 11.7237 | 9.03655 | 0.6 | 1 | 2.92853 | 12.06151 | 0.596921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.4338 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 8.534 | 2.7674 | air |  |
| 3 | infinity | 8.4 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.9639 | 2.55 | 1.6935 / 53.31 | element 2, asphere |
| 6 | -17.0828 | d6 | air | asphere |
| 7 | -32.5 | 0.7 | 1.76546 / 46.73 | element 3 |
| 8 | 6.4884 | 0.9134 | air | asphere |
| 9 | -25.5105 | 0.4 | 1.882997 / 40.76 | element 4 |
| 10 | 6.817 | 1.8 | 1.92286 / 20.88 | element 5 |
| 11 | -271.6795 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 9.884 | 1.3 | 1.60606 / 57.45 | element 6 |
| 14 | -22.2846 | 0.1 | air | asphere |
| 15 | 7.1506 | 1.55 | 1.518229 / 58.93 | element 7 |
| 16 | -15.3314 | 0.4 | 1.882997 / 40.76 | element 8 |
| 17 | 9.1229 | d17 | air |  |
| 18 | 14.454 | 3.45 | 1.6935 / 53.22 | element 9, asphere |
| 19 | -5.9015 | 0.6 | 1.903658 / 31.31 | element 10 |
| 20 | -11.3005 | d20 | air |  |
| 21 | 13.5798 | 2.6 | 1.603001 / 65.44 | element 11 |
| 22 | -7.4747 | 0.4 | 1.834 / 37.16 | element 12 |
| 23 | 11.3288 | d23 | air |  |
| 24 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.5868E-05 | -3.059E-07 | -2.0722E-09 |
| 6 | 0 | 8.0251E-06 | 7.3125E-09 | -2.2613E-09 |
| 8 | 0 | -4.1755E-04 | -1.7098E-06 | 2.2834E-08 |
| 14 | 0 | 8.4863E-05 | 0 | 0 |
| 18 | -0.105 | -1.4033E-04 | 2.286E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15199 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59951 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.12682 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.14959 | mm | 0.0406 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59908 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 24.23671 | mm | 0.0969 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59747 | mm | 0.0121 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- The printed half angles of view at the intermediate and telephoto positions (20.01 and 11.72
  degrees) do not fit the image height 4.05 (they give about 3.70 and 5.13 mm); they look
  misprinted.
