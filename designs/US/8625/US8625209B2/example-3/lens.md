# Camera lens, 9 elements, 40 mm, f/2.88

- lens: US8625209B2/example-3
- source: US8625209B2
- example: Example 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 40
- f_number: 2.88
- half_field_deg: 19.5
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 9 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/2.88, with a half field of 19.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d11 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40 | 2.88 | 19.5 | infinity | 0 | 1.18314 | 16.51911 | 46.008324 |
| 2 | not given | not given | not given | 44.4385 | -0.5 | 9.52138 | 10.89505 | 48.689304 |
| 3 | not given | not given | not given | 2.9546 | -1 | 17.27378 | 6.76689 | 50.032541 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1863 | 6 | 1.79504 / 28.69 | element 1 |
| 2 | 58.875 | 1 | air |  |
| 3 | 68.1995 | 2 | 1.743997 / 44.78 | element 2 |
| 4 | 13.4885 | 5 | air |  |
| 5 | -387.597 | 1.5 | 1.620411 / 60.29 | element 3 |
| 6 | 31.0506 | d6 | air | asphere |
| 7 | 24.5747 | 3 | 1.62299 / 58.22 | element 4 |
| 8 | 471.9307 | 6.9485 | air |  |
| 9 | -112.8792 | 5 | 1.7725 / 49.61 | element 5, asphere |
| 10 | -11.0458 | 2 | 1.66446 / 35.91 | element 6 |
| 11 | 205.9194 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -248.9403 | 3.5 | 1.5168 / 64.12 | element 7 |
| 14 | -27.1694 | 0.2717 | air |  |
| 15 | 61.5115 | 3.5 | 1.49782 / 82.56 | element 8 |
| 16 | -55.2687 | 3.9511 | air |  |
| 17 | 23.7808 | 1.5 | 1.75692 / 31.59 | element 9 |
| 18 | 17.8693 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.6913 | -4.44731E-05 | 1.55016E-08 | -8.34543E-10 | 4.47883E-13 |
| 9 | 70.6641 | -4.22998E-05 | 1.07281E-07 | -3.85959E-09 | 2.63986E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.0 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.00839 | mm | 0.184 | printed | lens table of Example 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Example 3 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 48.68939 | mm | 0.195 | printed | lens table of Example 3 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Example 3 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 50.03265 | mm | 0.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
