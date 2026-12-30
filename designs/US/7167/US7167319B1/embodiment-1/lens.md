# Zoom lens, 6 elements

- lens: US7167319B1/embodiment-1
- source: US7167319B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.4515 | 0.6 | 1.525 / 56.3 | element 1 |
| 2 | 11.0505 | 1.5748 | air | asphere |
| 3 | 2 | 1.1118 | 1.804 / 46.5 | element 2, stop |
| 4 | -5.2023 | 0.1 | air |  |
| 5 | -3.2432 | 0.742 | 1.805 / 25.5 | element 3 |
| 6 | -17.5112 | 0.3391 | air |  |
| 7 | 2.9675 | 0.6072 | 1.607 / 27.6 | element 4, asphere |
| 8 | 1.5177 | 0.6651 | air | asphere |
| 9 | -9.0822 | 0.8 | 1.525 / 56.3 | element 5, asphere |
| 10 | -50.9269 | 0.8051 | air | asphere |
| 11 | 26.559 | 1.3548 | 1.805 / 25.5 | element 6 |
| 12 | -8.2526 | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 39.0062 | -4.0574E-03 | -1.5071E-03 | -1.14035E-04 | 9.22284E-06 |
| 7 | -17.1964 | -1.97602E-02 | -1.22007E-01 | 6.30003E-02 | -4.58731E-02 |
| 8 | -0.1246 | -6.69706E-02 | -6.12734E-02 | 3.53452E-02 | -9.16573E-03 |
| 9 | -10 | 3.67969E-03 | 9.51233E-03 | -1.95842E-03 | 1.69337E-04 |
| 10 | -10 | -6.79528E-03 | 4.3088E-03 | -7.83427E-04 | 1.17297E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.093 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.667 mm follows from the table.
