# Zoom lens, 6 elements, not given mm

- lens: US7167319B1/embodiment-1
- source: US7167319B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Foxlink Image Technology Co., Ltd. from the patent "Zoom lens system". It has 6
elements and 5 aspheric surfaces. The patent prints no focal length; the table gives 4.667 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | not given | not given | not given | 1.5748 | 0.6651 | 0.8051 |
| 2 | not given | not given | not given | 0.1 | 1.606 | 1.3391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.4515 | 0.6 | 1.525 / 56.3 | element 1 |
| 2 | 11.0505 | d2 | air | asphere |
| 3 | 2 | 1.1118 | 1.804 / 46.5 | element 2, stop |
| 4 | -5.2023 | 0.1 | air |  |
| 5 | -3.2432 | 0.742 | 1.805 / 25.5 | element 3 |
| 6 | -17.5112 | 0.3391 | air |  |
| 7 | 2.9675 | 0.6072 | 1.607 / 27.6 | element 4, asphere |
| 8 | 1.5177 | d8 | air | asphere |
| 9 | -9.0822 | 0.8 | 1.525 / 56.3 | element 5, asphere |
| 10 | -50.9269 | d10 | air | asphere |
| 11 | 26.559 | 1.3548 | 1.805 / 25.5 | element 6 |
| 12 | -8.2526 | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 39.0062 | -0.0040574 | -0.0015071 | -0.000114035 | 9.22284e-06 |
| 7 | -17.1964 | -0.0197602 | -0.122007 | 0.0630003 | -0.0458731 |
| 8 | -0.1246 | -0.0669706 | -0.0612734 | 0.0353452 | -0.00916573 |
| 9 | -10 | 0.00367969 | 0.00951233 | -0.00195842 | 0.000169337 |
| 10 | -10 | -0.00679528 | 0.0043088 | -0.000783427 | 0.000117297 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.3 | mm | 0.015 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.3 | mm | 0.015 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this
  example. The lens was taken because real rays focus sharply at the image plane that the printed
  distances give.
- The lens has two fixed positions. The patent prints no focal length of the whole lens.
