# Zoom lens, 10 elements, 6.28 to 21 mm, f/2.66 to 2

- lens: US7227700B2/example-2
- source: US7227700B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 21
- f_number: 2.66 to 2
- half_field_deg: 43.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide zoom lens system". It has 10 elements and 3
aspheric surfaces. The focal length is 6.28 to 21 mm at f/2.66 to 2, with a half field of 43.63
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

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.66 | 43.635 | 12.08055 | 12 | 6.58002 | 0.990277 |
| 2 | 11.5 | not given | 21.8175 | 0.3 | 8.80879 | 14.74501 | 0.990482 |
| 3 | 21 | 2 | 43.635 | 0.3 | 0.6605 | 29.60466 | 0.990988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.1661 | 2.2 | 1.79248 / 45.1 | element 1 |
| 2 | 7.3301 | 6 | air | asphere |
| 3 | -19.1 | 1.4 | 1.497 / 81.61 | element 2 |
| 4 | -482.0106 | 2.8 | air |  |
| 5 | 40.6647 | 2.4 | 1.79504 / 28.55 | element 3 |
| 6 | -98.6176 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | infinity | 0.5 | air |  |
| 9 | 9.2906 | 2.6 | 1.58332 / 59.1 | element 4, asphere |
| 10 | -54.8308 | 0.6 | air |  |
| 11 | 10.0228 | 3 | 1.6393 / 44.89 | element 5 |
| 12 | -11.5553 | 0.9 | 1.834 / 37.17 | element 6 |
| 13 | 6.9627 | 1 | air |  |
| 14 | 20.1915 | 0.8 | 1.801 / 34.96 | element 7 |
| 15 | 6.7448 | 3 | 1.497 / 81.61 | element 8 |
| 16 | -23.4554 | d16 | air |  |
| 17 | 15.7144 | 3.6 | 1.60602 / 57.44 | element 9, asphere |
| 18 | -50.4093 | 0.9 | 1.84666 / 23.78 | element 10 |
| 19 | 872.601 | 1.13716 | air |  |
| 20 | infinity | 2.76 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5349 | -3.0203E-05 | 9.0522E-08 | -4.251E-10 | -2.1943E-11 |
| 9 | -0.4789 | 0 | 2.9909E-07 | 1.1243E-08 | -4.7738E-11 |
| 17 | 0.0404 | -6.4617E-06 | -9.3515E-08 | 1.5969E-08 | -1.6626E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.635 deg, position 1 | 5.7 | mm | 0.114 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0105 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
