# Zoom lens, 16 elements, 10.3 to 97 mm, f/3.5 to 5.6

- lens: US9989744B2/example-2
- source: US9989744B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 3.5 to 5.6
- half_field_deg: 39.9 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for producing variable magnification optical system". It has 16 elements and 3
aspheric surfaces. The focal length is 10.3 to 97 mm at f/3.5 to 5.6, with a half field of 39.9 to
4.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d16 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 39.9 | 2 | 18.865 | 5.283 | 2.502 | 7.241 | 14.350639 |
| 2 | 50 | 5.2 | 9.02 | 30.607 | 3.375 | 4.127 | 3.658 | 3.302 | 33.716305 |
| 3 | 97 | 5.6 | 4.685 | 41.889 | 2 | 1.4 | 6.385 | 3.3 | 35.289715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.271 | 1.6 | 1.95 / 29.37 | element 1 |
| 2 | 49.424 | 6.736 | 1.49782 / 82.51 | element 2 |
| 3 | -163.134 | 0.1 | air |  |
| 4 | 42.661 | 5.13 | 1.804 / 46.6 | element 3 |
| 5 | 174.429 | d5 | air |  |
| 6 | 81.138 | 1.2 | 1.816 / 46.59 | element 4, asphere |
| 7 | 8.43 | 3.674 | air |  |
| 8 | -20.479 | 1 | 1.883 / 40.76 | element 5 |
| 9 | 120 | 0.1 | air |  |
| 10 | 20.642 | 3.336 | 1.80809 / 22.74 | element 6 |
| 11 | -21.855 | 1 | 1.83481 / 42.73 | element 7 |
| 12 | -2443.66 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 32.818 | 1 | 1.954 / 33.46 | element 8 |
| 15 | 12.652 | 3.417 | 1.75484 / 52.35 | element 9 |
| 16 | -38.178 | d16 | air |  |
| 17 | 14.363 | 4.402 | 1.49782 / 82.51 | element 10 |
| 18 | -19.407 | 1 | 1.88087 / 27.51 | element 11 |
| 19 | -31.773 | 2.035 | air |  |
| 20 | -36.627 | 1 | 1.883 / 40.66 | element 12, asphere |
| 21 | 7.873 | 2.75 | 1.95 / 29.37 | element 13 |
| 22 | 20.46 | d22 | air |  |
| 23 | 34.272 | 3.115 | 1.618 / 63.34 | element 14, asphere |
| 24 | -25.939 | 0.1 | air |  |
| 25 | 29.742 | 4.552 | 1.58144 / 40.98 | element 15 |
| 26 | -10.558 | 1.2 | 1.954 / 33.46 | element 16 |
| 27 | -228.6 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.03E-06 | 2.6E-08 | -4.85E-10 |
| 20 | 0 | 2.72E-05 | -6.63E-08 | 0 |
| 23 | 0 | -9.13E-06 | 3.14E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.35 | mm | 0.0574 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.9 deg, position 1 | 8.19 | mm | 0.164 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.71 | mm | 0.135 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.29 | mm | 0.141 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
