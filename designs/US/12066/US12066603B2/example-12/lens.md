# Camera lens, 8 elements, 0.574 mm, f/3.76

- lens: US12066603B2/example-12
- source: US12066603B2
- example: Example 12, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.57445 to 0.58774
- f_number: 3.7639 to 3.8219
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system including three lens
units of −++ refractive powers, and image pickup apparatus using the same". It has 8 elements and
one aspheric surface. The focal length is 0.574 mm at f/3.76.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 0.57445 | 3.7639 | 12 | 0.31000 | 0.84053 |
| 2 | 0.58774 | 3.8219 | 2.3 | 0.75760 | 0.39293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 0.5867 | 0.7292 | air | asphere |
| 3 | -2.9628 | 0.25 | 1.7725 / 49.6 | element 2 |
| 4 | 1.8141 | 0.64 | 1.84666 / 23.78 | element 3 |
| 5 | -3.6936 | d5 | air |  |
| 6 | 1.4089 | 0.5984 | 1.6516 / 58.55 | element 4 |
| 7 | 1.5806 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 3.0016 | 0.33 | 1.497 / 81.54 | element 5 |
| 10 | -2.8548 | 0.2 | air |  |
| 11 | 3.227 | 0.5193 | 1.497 / 81.54 | element 6 |
| 12 | -0.95 | 0.5877 | 1.84666 / 23.78 | element 7 |
| 13 | -1.986 | 0.2 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.8314 | air |  |
| 16 | 1.499 | 0.4755 | 1.6516 / 58.55 | element 8 |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.0256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.9151 | 1.8116E+00 | -3.8819E+00 | 7.7408E+00 | -6.1502E+00 | -1.6103E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.57445 | mm | 0.0023 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.58774 | mm | 0.00235 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.045069 |  | 0.00045 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.193515 |  | 0.0019 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints two settings, the far point (position 1) and the near point (position 2) of the
  object. The object distance counts from surface 1.
