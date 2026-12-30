# Zoom lens, 7 elements, 4.43 to 17.38 mm, f/1.63 to 4.72

- lens: US8804250B2/example-3
- source: US8804250B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 17.38
- f_number: 1.63 to 4.72
- half_field_deg: 42.7 to 12.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 7 elements and 3 aspheric surfaces. The focal length is 4.43 to
17.38 mm at f/1.63 to 4.72, with a half field of 42.7 to 12.73 degrees. The table gives 3 positions.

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
| 1 | 4.43 | 1.63 | 42.705 | 20.0749 | 4.2392 | 0.539997 |
| 2 | 8.8 | 3.11 | 24.595 | 7.9724 | 9.5922 | 0.539935 |
| 3 | 17.38 | 4.72 | 12.73 | 1.9157 | 20.1022 | 0.539741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1644.8249 | 1.05 | 1.7905 / 44.98 | element 1 |
| 2 | 5.7173 | 3.37 | air | asphere |
| 3 | 12.2365 | 1.7 | 1.92286 / 20.88 | element 2 |
| 4 | 24.0014 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 8.0008 | 2.5 | 1.72903 / 54.04 | element 3, asphere |
| 7 | -204.7614 | 0.1 | air | asphere |
| 8 | 9.0605 | 2.7 | 1.804 / 46.58 | element 4 |
| 9 | -21.3855 | 0.8 | 2.001 / 29.14 | element 5 |
| 10 | 5.0294 | 0.85 | air |  |
| 11 | 18.1102 | 1.75 | 1.603 / 65.47 | element 6 |
| 12 | -19.1023 | d12 | air |  |
| 13 | 25.6091 | 1.55 | 1.618 / 63.38 | element 7 |
| 14 | -28.3134 | 2.5403 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 16 | infinity | 0.29 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.713 | -2.7953E-05 | 1.61101E-06 | -7.55213E-08 | 6.33322E-10 |
| 6 | 0 | -1.14385E-04 | -1.39804E-06 | 0 | 0 |
| 7 | 0 | 8.78698E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.013 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.705 deg, position 1 | 3.5 | mm | 0.07 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.013 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.38 | mm | 0.0695 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.013 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
