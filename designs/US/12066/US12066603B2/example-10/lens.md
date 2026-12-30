# Camera lens, 9 elements, 0.75 mm, f/3.63

- lens: US12066603B2/example-10
- source: US12066603B2
- example: Example 10, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.75036 to 0.74853
- f_number: 3.6332 to 3.6154
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system including three lens
units of −++ refractive powers, and image pickup apparatus using the same". It has 9 elements and 5
aspheric surfaces. The focal length is 0.75 mm at f/3.63.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 0.75036 | 3.6332 | 15.8 | 0.60084 | 1.02333 |
| 2 | 0.74853 | 3.6154 | 2.62 | 1.19477 | 0.42940 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 1.1014 | 0.7055 | air | asphere |
| 3 | 4.9262 | 0.25 | 1.883 / 40.76 | element 2 |
| 4 | 2.2 | d4 | air |  |
| 5 | infinity | 0.4 | 1.494 / 75.01 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | 1.8277 | 0.517 | 1.51633 / 64.14 | element 3, asphere |
| 8 | 2.3331 | d8 | air | asphere |
| 9 | 4.0162 | 0.4161 | 1.95906 / 17.47 | element 4 |
| 10 | -3.2257 | 0.1 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | -1.5381 | 0.25 | 1.883 / 40.76 | element 5 |
| 13 | 2.2458 | 0.54 | 1.48749 / 70.23 | element 6 |
| 14 | -1.3 | 0.2 | air |  |
| 15 | -9.0844 | 0.8 | 1.497 / 81.54 | element 7 |
| 16 | -1.2998 | 0.25 | 1.84666 / 23.78 | element 8 |
| 17 | -5.5081 | 0.1 | air |  |
| 18 | 3.9469 | 0.9447 | 1.497 / 81.54 | element 9, asphere |
| 19 | -1.6844 | 0.65 | air | asphere |
| 20 | infinity | 0.2 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.2 | air |  |
| 22 | infinity | 4.3 | 1.63854 / 55.38 |  |
| 23 | infinity | 0.35 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.0428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.2853 | 1.3338E-01 | 2.5305E-02 | -4.2323E-02 | 2.6226E-02 | -1.2684E-09 |
| 7 | 0 | -6.441E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | -9.2071E-02 | 0 | 0 | 0 | 0 |
| 18 | 0 | -1.399E-02 | 1.2717E-02 | 1.9476E-04 | 0 | 0 |
| 19 | 0 | 2.4646E-02 | 4.1843E-03 | 7.7537E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.75036 | mm | 0.003 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.74853 | mm | 0.00299 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.044776 |  | 0.00045 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.209826 |  | 0.0021 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints two settings, the far point (position 1) and the near point (position 2) of the
  object. The object distance counts from surface 1.
