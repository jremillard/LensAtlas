# Zoom lens, 9 elements, 6.28 to 21 mm, f/2.68 to 2

- lens: US7227700B2/example-9
- source: US7227700B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 21
- f_number: 2.68 to 2
- half_field_deg: 43.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 6.28 to 21 mm at f/2.68 to 2, with a half field of 43.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.68 | 43.65 | 15.89963 | 11.03712 | 8.5756 | 0.989986 |
| 2 | 11.5 | not given | 21.825 | 0.34444 | 11.03712 | 17.05747 | 0.989978 |
| 3 | 21 | 2 | 43.65 | 0.3 | 2.61574 | 32.49381 | 0.989972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.26 | 2.2 | 1.754 / 45.53 | element 1 |
| 2 | 8.2752 | 6.4 | air | asphere |
| 3 | -36.5301 | 1.3 | 1.497 / 81.61 | element 2 |
| 4 | 16.3217 | 2.2 | air |  |
| 5 | 21.407 | 2.7 | 1.85026 / 32.35 | element 3 |
| 6 | 372.1116 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | infinity | 0.5 | air |  |
| 9 | 11.0529 | 2.6 | 1.58332 / 59.1 | element 4, asphere |
| 10 | -63.4954 | 0.6 | air |  |
| 11 | 18.0254 | 5.1998 | 1.762 / 40.11 | element 5 |
| 12 | -46.1146 | 0.9 | 2.0033 / 28.27 | element 6 |
| 13 | 8.6064 | 0.9 | air |  |
| 14 | 29.3683 | 2.2 | 1.497 / 81.61 | element 7 |
| 15 | -17.4089 | d15 | air |  |
| 16 | 15.4428 | 3.9 | 1.60602 / 57.44 | element 8, asphere |
| 17 | -51.213 | 1 | 1.84666 / 23.78 | element 9 |
| 18 | 452.1588 | 1.2232 | air |  |
| 19 | infinity | 1.72 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.764 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6667 | 1.4126E-05 | 2.1795E-07 | 5.1573E-11 | 1.618E-12 |
| 9 | -1.0149 | 1.6955E-06 | -7.1764E-08 | 3.0441E-09 | -4.1977E-11 |
| 16 | 0.2219 | -4.7003E-06 | -1.5328E-07 | 1.0209E-08 | -9.8141E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.65 deg, position 1 | 5.7 | mm | 0.114 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0105 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
