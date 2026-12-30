# Camera lens, 7 elements, 39.241 mm, f/2.92

- lens: US8797659B2/example-4
- source: US8797659B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 39.241
- f_number: 2.92
- half_field_deg: 15.409
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Optics, Inc. from the patent "Macro lens and imaging apparatus". It
has 7 elements and 4 aspheric surfaces. The focal length is 39.241 mm at f/2.92, with a half field
of 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d9 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.241 | 2.92 | 15.409 | infinity | 0 | 34.398 | 5.15 | 1.001579 |
| 2 | not given | 4.289 | not given | 95.592 | -0.5 | 19.327 | 20.221 | 1.005502 |
| 3 | not given | 5.679 | not given | 70.572 | -1 | 4.3 | 35.248 | 1.012678 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.216 | 2 | 1.497 / 81.61 | element 1, asphere |
| 2 | -26.742 | d2 | air | asphere |
| 3 | infinity | 0.6 | air | stop |
| 4 | 12.679 | 4.501 | 1.72916 / 54.66 | element 2 |
| 5 | -104.766 | 1.019 | air |  |
| 6 | -57.168 | 0.8 | 1.68893 / 31.16 | element 3 |
| 7 | 16.626 | 2.298 | air |  |
| 8 | -61.949 | 1.306 | 1.58313 / 59.38 | element 4, asphere |
| 9 | -32.364 | d9 | air | asphere |
| 10 | -31.472 | 1.95 | 1.90366 / 31.31 | element 5 |
| 11 | -17.916 | 1.707 | air |  |
| 12 | -16.501 | 0.8 | 1.68893 / 31.16 | element 6 |
| 13 | 27.828 | 2.739 | air |  |
| 14 | 33.012 | 3.502 | 1.90366 / 31.31 | element 7 |
| 15 | -84.494 | 12.231 | air |  |
| 16 | infinity | 4 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.45079E-05 | 9.43548E-08 | 3.1755E-10 | -1.3482E-12 |
| 2 | 0 | -2.28821E-05 | 1.00645E-07 | 1.66808E-10 | -8.57696E-13 |
| 8 | 0 | -5.59147E-05 | 4.42255E-06 | 6.14128E-08 | -6.33674E-10 |
| 9 | 0 | 6.32831E-05 | 4.92341E-06 | 5.06627E-08 | 3.73122E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.241 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.004 | printed | lens table of Example 4 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Example 4 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 1.002 | mm | 0.00401 | printed | lens table of Example 4 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Example 4 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 1.006 | mm | 0.00402 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
