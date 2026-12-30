# Zoom lens, 10 elements, 5.55 to 52.48 mm, f/3.58 to 5.86

- lens: US8379319B2/example-2
- source: US8379319B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.55 to 52.48
- f_number: 3.58 to 5.86
- half_field_deg: 37.6 to 4.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 5.55 to
52.48 mm at f/3.58 to 5.86, with a half field of 37.6 to 4.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.55 | 3.58 | 37.6 | 0.9 | 10.4 | 4.4 | 3.5281 | 0.483739 |
| 2 | 25.43 | 4.79 | 9.05 | 15.2594 | 1.6003 | 5.4283 | 9.2214 | 0.425394 |
| 3 | 52.48 | 5.86 | 4.35 | 20.3998 | 0.7001 | 15.3976 | 3.269 | 0.580569 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.2257 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 31.1379 | 2.8 | 1.49782 / 82.56 | element 2 |
| 3 | -241.9161 | 0.1 | air |  |
| 4 | 21.805 | 2.4 | 1.729157 / 54.68 | element 3 |
| 5 | 57.955 | d5 | air |  |
| 6 | 66.9983 | 0.9 | 1.85135 / 40.04 | element 4, asphere |
| 7 | 5.4606 | 2.65 | air | asphere |
| 8 | -21.078 | 0.6 | 1.816 / 46.62 | element 5 |
| 9 | 13.1978 | 0.4 | air |  |
| 10 | 10.1022 | 1.25 | 1.94595 / 17.98 | element 6 |
| 11 | 54.7575 | d11 | air |  |
| 12 | infinity | 0.5 | air |  |
| 13 | 6.1623 | 2.2 | 1.59252 / 67.87 | element 7, stop, asphere |
| 14 | -12.3085 | 0.55 | air |  |
| 15 | 6.6513 | 1.7 | 1.729157 / 54.68 | element 8 |
| 16 | -9.9468 | 0.45 | 1.85026 / 32.35 | element 9 |
| 17 | 3.8922 | d17 | air |  |
| 18 | 10.2562 | 2.8 | 1.48749 / 70.45 | element 10 |
| 19 | -39.5485 | d19 | air |  |
| 20 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 21 | infinity | 0.39 | air |  |
| 22 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.3815E-04 | -3.9819E-06 | 0 | 0 |
| 7 | -0.1431 | 5.9085E-04 | 3.6574E-05 | -3.2381E-07 | 7.9874E-08 |
| 13 | -0.68 | -5.1347E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.55 | mm | 0.0222 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.86977 | mm | 0.0195 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.6 deg, position 1 | 4.05 | mm | 0.081 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 25.43 | mm | 0.102 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.50448 | mm | 0.042 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 52.48 | mm | 0.21 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.70677 | mm | 0.0262 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
