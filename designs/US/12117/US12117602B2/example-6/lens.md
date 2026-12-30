# Camera lens, 8 elements, 0.704 mm, f/3.61

- lens: US12117602B2/example-6
- source: US12117602B2
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.70373 to 0.69457
- f_number: 3.6056 to 3.5439
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 8 elements and 3 aspheric surfaces. The focal length is 0.704 mm
at f/3.61.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.70373 | 3.6056 | 15 | 0.26500 | 1.23330 |
| 2 | 0.69457 | 3.5439 | 1.73 | 1.03032 | 0.46798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 0.7856 | 0.65 | air | asphere |
| 3 | infinity | 0.4 | 1.494 / 75.01 |  |
| 4 | infinity | d4 | air |  |
| 5 | 1.9309 | 0.4597 | 1.497 / 81.54 | element 2, asphere |
| 6 | 2.8631 | d6 | air |  |
| 7 | 8.2193 | 0.5563 | 1.72825 / 28.46 | element 3 |
| 8 | -0.8058 | 0.3 | 1.816 / 46.62 | element 4 |
| 9 | -2.4732 | 0.1 | air |  |
| 10 | infinity | 0.6013 | air | stop |
| 11 | 9.1375 | 0.4871 | 1.497 / 81.54 | element 5 |
| 12 | -2.2107 | 0.257 | 1.80518 / 25.42 | element 6 |
| 13 | 1.671 | 0.6818 | 1.497 / 81.54 | element 7 |
| 14 | -1.7198 | 0.1 | air |  |
| 15 | 2.9755 | 0.5709 | 1.497 / 81.54 | element 8, asphere |
| 16 | -5.8213 | 0.6 | air |  |
| 17 | infinity | 3.2 | 1.883 / 40.76 |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.0263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1 | 3.538E-02 | 0 | 7.105E-02 |
| 5 | 0 | -1.583E-02 | 4.2282E-02 | 1.6255E-02 |
| 15 | 0 | 2.1314E-03 | 1.0242E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.70373 | mm | 0.00281 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.69457 | mm | 0.00278 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.044525 |  | 0.00045 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.275741 |  | 0.0028 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints two settings, the far point (position 1) and the near point (position 2) of the
  object. The object distance counts from surface 1.
