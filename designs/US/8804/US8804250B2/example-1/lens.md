# Zoom lens, 7 elements, 4.43 to 17.38 mm, f/1.84 to 5.33

- lens: US8804250B2/example-1
- source: US8804250B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 17.38
- f_number: 1.84 to 5.33
- half_field_deg: 42.68 to 12.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 7 elements and 3 aspheric surfaces. The focal length is 4.43 to
17.38 mm at f/1.84 to 5.33, with a half field of 42.68 to 12.69 degrees. The table gives 3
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 4.43 | 1.84 | 42.68 | 17.2842 | 4.8625 | 0.540082 |
| 2 | 8.8 | 3.46 | 24.63 | 7.0376 | 10.5948 | 0.540102 |
| 3 | 17.38 | 5.33 | 12.69 | 1.9096 | 21.8493 | 0.540637 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -300.3441 | 1.05 | 1.7905 / 44.98 | element 1 |
| 2 | 5.0794 | 2.8 | air | asphere |
| 3 | 11.0779 | 1.7 | 1.92286 / 20.88 | element 2 |
| 4 | 23.8854 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.087 | 2.15 | 1.72903 / 54.04 | element 3, asphere |
| 7 | 214.4751 | 0.1 | air | asphere |
| 8 | 8.0391 | 2.2 | 1.804 / 46.58 | element 4 |
| 9 | -33.8524 | 0.55 | 2.001 / 29.14 | element 5 |
| 10 | 4.6586 | 0.76 | air |  |
| 11 | 16.3728 | 1.75 | 1.603 / 65.47 | element 6 |
| 12 | -18.8771 | d12 | air |  |
| 13 | 19.3251 | 1.55 | 1.618 / 63.38 | element 7 |
| 14 | -44.4565 | 2.5373 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 16 | infinity | 0.29 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5477 | -2.16581E-04 | -4.09263E-06 | 7.89283E-09 | -2.25386E-09 |
| 6 | 0 | -1.65945E-04 | -3.47161E-06 | 0 | 0 |
| 7 | 0 | 7.2181E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.013 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.68 deg, position 1 | 3.5 | mm | 0.07 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.013 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.38 | mm | 0.0695 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.014 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
