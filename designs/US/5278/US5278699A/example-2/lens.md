# Zoom lens, 8 elements, 36.1 to 68 mm, f/4.4 to 8.3

- lens: US5278699A/example-2
- source: US5278699A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 68
- f_number: 4.4 to 8.3
- half_field_deg: 30.3 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 36.1 to 68 mm at f/4.4 to 8.3, with a half field of 30.3 to
17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36.1 | 4.4 | 30.3 | 7.93 | 9.219706 |
| 2 | 50 | 6.1 | 23.1 | 4.97 | 20.695174 |
| 3 | 68 | 8.3 | 17.5 | 2.93 | 35.599623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.532 | 1.85 | 1.53172 / 48.9 | element 1 |
| 2 | 32.843 | 1.28 | air |  |
| 3 | -18.916 | 1.39 | 1.73077 / 40.5 | element 2 |
| 4 | -74.92 | 1.79 | air | asphere |
| 5 | -66.046 | 2.03 | 1.48749 / 70.2 | element 3 |
| 6 | -15.222 | 0.1 | air |  |
| 7 | -317.259 | 2.78 | 1.51633 / 64.1 | element 4 |
| 8 | -10.337 | 1.48 | 1.84666 / 23.8 | element 5 |
| 9 | -12.937 | d9 | air |  |
| 10 | -33.749 | 2.65 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -15.581 | 2.59 | air |  |
| 12 | -11.092 | 1.33 | 1.72 / 50.3 | element 7 |
| 13 | -38.299 | 3.21 | air |  |
| 14 | -10.954 | 1.42 | 1.6779 / 50.7 | element 8 |
| 15 | -23.249 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.0627284E-04 | 2.0889839E-06 | -7.8624126E-08 | 1.9229557E-09 |
| 10 | 0 | 5.7738292E-05 | 1.2299472E-06 | -7.9635417E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.21 | mm | 0.0368 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.69 | mm | 0.0828 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.56 | mm | 0.142 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 10, A6. The table gives -1.2299472E-06, and this file uses
  1.2299472E-06 (another sign). Of all changes of one number it makes the picture sharpest: the blur
  on the axis is about 7 times smaller, and over the field about 19 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
