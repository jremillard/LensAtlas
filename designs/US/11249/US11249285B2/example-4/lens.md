# Camera lens, 5 elements

- lens: US11249285B2/example-4
- source: US11249285B2
- example: Example 4, in text.md
- type: camera lens
- elements: 5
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

A camera lens by KYOCERA Corporation from the patent "Imaging lens with five lenses of --+-+
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 4.402 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.06 | 3.15 | 1.51633 / 64.1 | element 1 |
| 2 | 4.567 | 7.66 | air |  |
| 3 | -5.351 | 3 | 1.804 / 46.6 | element 2 |
| 4 | -6.876 | 1 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.711 | 2.69 | 1.53775 / 74.7 | element 3, asphere |
| 7 | -8.517 | 1.56 | air | asphere |
| 8 | 17.424 | 1.2 | 1.80809 / 22.8 | element 4 |
| 9 | 4.315 | 0.1 | air |  |
| 10 | 4.677 | 3.54 | 1.48749 / 70.2 | element 5, asphere |
| 11 | -527.796 | 3.49 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -2.19052 | 9.027E-04 | -4.2E-06 | -1.134E-06 | -3.393E-08 |
| 7 | 0 | 1.929E-03 | -8.131E-05 | 1.646E-06 | -7.612E-08 |
| 10 | 0.36617 | 2.702E-03 | -2.153E-04 | -4.698E-07 | -6.187E-08 |
| 11 | 1 | 3.434E-03 | 5.346E-05 | -1.551E-06 | 4.036E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.088 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.402 mm follows from the table.
