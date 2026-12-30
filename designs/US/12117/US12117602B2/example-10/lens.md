# Camera lens, 12 elements, 0.75 mm, f/3.64

- lens: US12117602B2/example-10
- source: US12117602B2
- example: Example 10, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.75032 to 0.75450
- f_number: 3.6403 to 3.6358
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 0.75 mm
at f/3.64.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.75032 | 3.6403 | 20 | 0.40585 | 0.96324 |
| 2 | 0.75450 | 3.6358 | 2.7 | 0.95462 | 0.41446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 1.3766 | 0.5408 | air | asphere |
| 3 | infinity | 0.4 | 1.494 / 75.01 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | -8.1026 | 0.435 | 1.883 / 40.76 | element 2 |
| 6 | 2.8146 | d6 | air |  |
| 7 | 2.6512 | 0.4886 | 1.51633 / 64.14 | element 3, asphere |
| 8 | 4.1408 | d8 | air | asphere |
| 9 | -10.0924 | 0.7107 | 1.816 / 46.62 | element 4 |
| 10 | 5.6745 | 0.6175 | 1.54814 / 45.79 | element 5 |
| 11 | -3.276 | 0.1 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 1.7391 | 0.8527 | 1.69895 / 30.13 | element 6 |
| 14 | -1.9645 | 0.2891 | 1.816 / 46.62 | element 7 |
| 15 | 1.8083 | 0.2 | air |  |
| 16 | 3.4408 | 0.7985 | 1.497 / 81.54 | element 8 |
| 17 | -1.9495 | 0.25 | 1.883 / 40.76 | element 9 |
| 18 | -4.8688 | 0.1 | air |  |
| 19 | 4.144 | 0.8767 | 1.497 / 81.54 | element 10 |
| 20 | -1.7027 | 0.25 | 1.84666 / 23.78 | element 11 |
| 21 | -6.8733 | 0.1 | air |  |
| 22 | 5.6133 | 0.8858 | 1.497 / 81.54 | element 12, asphere |
| 23 | -2.3 | 0.65 | air | asphere |
| 24 | infinity | 0.2 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.18 | air |  |
| 26 | infinity | 4.3 | 1.63854 / 55.38 |  |
| 27 | infinity | 0.35 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.0531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.2119 | 0 | 9.5398E-03 | -8.6284E-03 | -1.2475E-02 | -4.0707E-04 |
| 7 | -13.9021 | -3.0044E-02 | -5.5844E-02 | 0 | 0 | 0 |
| 8 | -33.7333 | -5.513E-02 | -1.5208E-02 | -1.9281E-02 | 0 | 0 |
| 22 | 0 | -1.1313E-02 | 0 | 0 | 0 | 0 |
| 23 | 0 | 1.2548E-02 | -1.3517E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.75032 | mm | 0.003 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.75450 | mm | 0.00302 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.035629 |  | 0.00036 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.201141 |  | 0.002 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints two settings, the far point (position 1) and the near point (position 2) of the
  object. The object distance counts from surface 1.
