# Zoom lens, 7 elements, 5.25 to 24.9 mm, f/1.85 to 5.79

- lens: US9588322B2/example-3
- source: US9588322B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 24.9
- f_number: 1.85 to 5.79
- half_field_deg: 44.95 to 11.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method for the zoom lens". It has 7 elements and 4 aspheric surfaces. The focal length is 5.25 to
24.9 mm at f/1.85 to 5.79, with a half field of 44.95 to 11.06 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.25 | 1.85 | 44.955 | 19.857 | 5.079 | 3.0038 |
| 2 | 11.73 | 3.48 | 23.1 | 7.2657 | 13.9789 | 2.4268 |
| 3 | 24.9 | 5.79 | 11.065 | 1.63 | 30.6294 | 2.1991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -208.871 | 1.05 | 1.7905 / 44.98 | element 1 |
| 2 | 6.2592 | 3.3 | air | asphere |
| 3 | 13.5388 | 1.65 | 2.00178 / 19.32 | element 2, conic |
| 4 | 25.5 | d4 | air | asphere |
| 5 | infinity | 0.35 | air | stop |
| 6 | 8.1028 | 2.55 | 1.72903 / 54.04 | element 3, asphere |
| 7 | -131.054 | 0.1 | air | asphere |
| 8 | 9.72 | 2.6 | 1.7725 / 49.62 | element 4 |
| 9 | -25.6683 | 0.6 | 2.001 / 29.14 | element 5 |
| 10 | 5.45 | 1.0519 | air |  |
| 11 | 23.65 | 1.9 | 1.65844 / 50.84 | element 6 |
| 12 | -23.6356 | 0.3 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 24.7993 | 1.95 | 1.618 / 63.34 | element 7 |
| 15 | -38.1072 | d15 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.12 |  |
| 17 | infinity | 0.3 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 19 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8759 | 8.50067E-05 | 7.73935E-07 | -3.00859E-08 | 2.1261E-10 |
| 3 | -0.7096 | 0 | 0 | 0 | 0 |
| 4 | 0 | -5.48169E-05 | 0 | 0 | 0 |
| 6 | -0.5771 | 0 | 2.07774E-08 | -1.23835E-08 | 3.32636E-10 |
| 7 | 0 | 4.45326E-05 | -4.23707E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.955 deg, position 1 | 4.3 | mm | 0.086 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.73 | mm | 0.0469 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 24.9 | mm | 0.0996 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
