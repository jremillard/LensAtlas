# Camera lens, 8 elements, 40 mm, f/3.74

- lens: US8625209B2/example-4
- source: US8625209B2
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 40
- f_number: 3.74
- half_field_deg: 20.12
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 8 elements and one aspheric surface.
The focal length is 40 mm at f/3.74, with a half field of 20.12 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d12 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40 | 3.74 | 20.12 | infinity | 0 | 8.57623 | 1.19345 | 38.999839 |
| 2 | not given | not given | not given | 96.9301 | -0.5 | 8.50273 | 25.76857 | 38.999671 |
| 3 | not given | not given | not given | 57.3148 | -1 | 8.3302 | 50.64488 | 38.999523 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 396.9772 | 0.9 | 1.603001 / 65.44 | element 1 |
| 2 | 15.2617 | 5.4721 | air |  |
| 3 | 33.4435 | 1.6072 | 1.697002 / 48.51 | element 2 |
| 4 | 113.4239 | d4 | air |  |
| 5 | 25.248 | 4.9525 | 1.73077 / 40.51 | element 3 |
| 6 | -94.5888 | 0.1 | air | asphere |
| 7 | 150.3433 | 1.3478 | 1.548144 / 45.89 | element 4 |
| 8 | 23.0988 | 1.3367 | air |  |
| 9 | infinity | 1.6473 | air | stop |
| 10 | -79.2718 | 0.9 | 1.755201 / 27.58 | element 5 |
| 11 | 33.0446 | 3.8964 | 1.5269 / 66.22 | element 6 |
| 12 | -17.8207 | d12 | air |  |
| 13 | 23.7631 | 3 | 1.755201 / 27.58 | element 7 |
| 14 | 21.2531 | 7.0818 | air |  |
| 15 | 86.0327 | 4 | 1.62041 / 60.32 | element 8 |
| 16 | 146.2019 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -43.1761 | 1.35E-05 | -8.6054E-09 | 1.9562E-10 | -1.3612E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.0 | mm | 0.16 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.00001 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Example 4 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 39.00001 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Example 4 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 39.00008 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 20.12 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
