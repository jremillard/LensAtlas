# Zoom lens, 11 elements, 3.5 to 136.15 mm, f/1.67 to 5.38

- lens: US7755845B2/example-2
- source: US7755845B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 136.15
- f_number: 1.67 to 5.38
- half_field_deg: 32.74 to 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 3.5 to 136.15 mm at f/1.67 to
5.38, with a half field of 32.74 to 0.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.5 | 1.67 | 32.74 | 0.6 | 32.37 | 9.62 | 8.42 | 1.354234 |
| 2 | 31.5 | 1.86 | 4.09 | 24.3 | 8.67 | 4.99 | 13.05 | 1.368661 |
| 3 | 136.15 | 5.38 | 0.95 | 30.52 | 2.44 | 18.52 | 0.5 | 1.321563 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.493 | 1.65 | 1.84666 / 23.4 | element 1 |
| 2 | 30.309 | 5.42 | 1.51633 / 64.1 | element 2 |
| 3 | 294.807 | 0.2 | air |  |
| 4 | 31.866 | 3.5 | 1.48749 / 70.2 | element 3 |
| 5 | 126.658 | 0.2 | air |  |
| 6 | 37.603 | 2.73 | 1.696797 / 55.5 | element 4 |
| 7 | 62.948 | d7 | air |  |
| 8 | 76.728 | 0.7 | 2.0033 / 28.3 | element 5 |
| 9 | 6.529 | 3.47 | air |  |
| 10 | -22.254 | 0.6 | 1.669979 / 39.3 | element 6 |
| 11 | 7.455 | 2.13 | 1.92286 / 18.9 | element 7 |
| 12 | 68.866 | d12 | air |  |
| 13 | infinity | 1.11 | air | stop |
| 14 | 23.853 | 1.97 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -500 | d15 | air | asphere |
| 16 | 20.088 | 2.9 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -49.325 | 0.35 | air | asphere |
| 18 | 475.741 | 0.65 | 1.92286 / 18.9 | element 10 |
| 19 | 21.567 | 3.34 | 1.603112 / 60.6 | element 11 |
| 20 | -17.6 | d20 | air |  |
| 21 | infinity | 0.3 | 1.514 / 70 |  |
| 22 | infinity | 1.51 | air |  |
| 23 | infinity | 1.78 | 1.544 / 60 |  |
| 24 | infinity | 0.6 | air |  |
| 25 | infinity | 0.75 | 1.49 / 70 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 1.886 | -9.412E-05 | -1.924E-06 | 0 | 0 |
| 15 | 0 | -4.069E-05 | -1.588E-06 | -1.767E-09 | 0 |
| 16 | -1.127 | -1.92E-06 | -1.776E-07 | -5.067E-09 | 5.419E-11 |
| 17 | 0 | 9.379E-05 | -4.655E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.73 | mm | 0.0549 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 31.5 | mm | 0.126 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.42 | mm | 0.0737 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 136.15 | mm | 0.545 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.7 | mm | 0.0681 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `bf_3` is printed as 5.70 and calculates to 5.79. The focal length is more
  than 130 mm there, so the rounding of the table and a slight refocus move the image by this much.
  The two other positions agree.
