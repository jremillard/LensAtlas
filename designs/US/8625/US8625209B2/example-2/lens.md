# Camera lens, 10 elements, 40 mm, f/2.88

- lens: US8625209B2/example-2
- source: US8625209B2
- example: Example 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 40
- f_number: 2.88
- half_field_deg: 19.49
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 10 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/2.88, with a half field of 19.49 degrees. The table gives 3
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
- Stop: surface 12.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d11 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40 | 2.88 | 19.49 | infinity | 0 | 1 | 13.66598 | 38.999887 |
| 2 | not given | not given | not given | 47.5259 | -0.5 | 9.05875 | 8.22089 | 44.44494 |
| 3 | not given | not given | not given | 5.859 | -1 | 16.14621 | 4.4848 | 48.18106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.8201 | 4.5 | 1.79504 / 28.69 | element 1 |
| 2 | 33.9496 | 1 | air |  |
| 3 | 30.3963 | 2 | 1.743997 / 44.78 | element 2 |
| 4 | 13.0095 | 6 | air |  |
| 5 | -134.2675 | 1.5 | 1.620411 / 60.29 | element 3 |
| 6 | 34.2828 | d6 | air | asphere |
| 7 | 30.0455 | 3 | 1.62299 / 58.22 | element 4 |
| 8 | -831.3457 | 6.7884 | air |  |
| 9 | -103.8283 | 5 | 1.7725 / 49.61 | element 5, asphere |
| 10 | -12.4216 | 1 | 1.66446 / 35.91 | element 6 |
| 11 | 290.6485 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -48.4187 | 3 | 1.5168 / 64.12 | element 7 |
| 14 | -27.6028 | 0.2717 | air |  |
| 15 | 77.0555 | 4 | 1.49782 / 82.56 | element 8 |
| 16 | -38.4386 | 11.737 | air |  |
| 17 | 32.4189 | 1.5 | 1.75692 / 31.59 | element 9 |
| 18 | 22.4877 | 2 | air |  |
| 19 | -119.4108 | 2 | 1.48749 / 70.45 | element 10 |
| 20 | -36.8363 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 4.4028 | -3.54778E-05 | -1.19811E-07 | 6.25359E-10 | -5.81834E-12 |
| 9 | 61.7848 | -2.809E-05 | 7.0281E-08 | -1.61839E-09 | 1.05385E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.0 | mm | 0.16 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.99972 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Example 2 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 44.44481 | mm | 0.178 | printed | lens table of Example 2 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Example 2 in text.md |
| bf_3 | image distance from the last surface of the table | position 3 | 48.1809 | mm | 0.193 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
