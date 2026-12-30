# Camera lens, 8 elements, 40 mm, f/3.29

- lens: US8625209B2/example-5
- source: US8625209B2
- example: Example 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 40
- f_number: 3.29
- half_field_deg: 20.9
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 8 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/3.29, with a half field of 20.9 degrees. The table gives 3 positions.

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
| 1 | 40 | 3.29 | 20.9 | infinity | 0 | 6.30494 | 3.1184 | 39.618964 |
| 2 | not given | not given | not given | 98.5215 | -0.5 | 6.15961 | 26.20066 | 39.618851 |
| 3 | not given | not given | not given | 58.4851 | -1 | 6.11646 | 49.2565 | 39.618644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -273.7305 | 0.9 | 1.60738 / 56.75 | element 1 |
| 2 | 15.6446 | 3.1901 | air | asphere |
| 3 | 405.5452 | 2.6801 | 1.6779 / 55.4 | element 2 |
| 4 | -43.7339 | d4 | air |  |
| 5 | 29.7252 | 2.9229 | 1.743997 / 44.78 | element 3 |
| 6 | -54.6146 | 2.9655 | air | asphere |
| 7 | -377.6456 | 0.9 | 1.548141 / 45.79 | element 4 |
| 8 | 22.4502 | 2 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -195.5871 | 0.9 | 1.717362 / 29.52 | element 5 |
| 11 | 30.8796 | 3.8786 | 1.518601 / 69.98 | element 6 |
| 12 | -17.6789 | d12 | air |  |
| 13 | 22.8508 | 3.1301 | 1.755199 / 27.51 | element 7 |
| 14 | 20.2392 | 1.8699 | air |  |
| 15 | 594.8761 | 1.5 | 1.699998 / 48.08 | element 8 |
| 16 | -540.1329 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.8565 | -1.3795E-05 | -2.1714E-07 | -3.2037E-10 | -1.6696E-11 |
| 6 | 0.7046 | 8.6493E-07 | 2.1477E-11 | 2.8966E-11 | -7.7021E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.0 | mm | 0.16 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.61907 | mm | 0.158 | printed | lens table of Example 5 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Example 5 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 39.61901 | mm | 0.158 | printed | lens table of Example 5 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Example 5 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 39.61887 | mm | 0.158 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 20.9 deg, position 1 | 15 | mm | 0.3 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
