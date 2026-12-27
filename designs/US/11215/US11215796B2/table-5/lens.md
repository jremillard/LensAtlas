# Camera lens, 5 elements, 3.67 mm

- lens: US11215796B2/table-5
- source: US11215796B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−++− refractive powers". It has 5 elements with spherical surfaces only.
The focal length is 3.67 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4494 | air | stop in the patent, stop |
| 2 | 1.4171 | 0.6222 | 1.5 / 81.6 | 1 in the patent, element 1, conic |
| 3 | 6.1293 | 0.1352 | air | 2 in the patent, conic |
| 4 | 6.4985 | 0.2 | 1.82 / 24.1 | 3 in the patent, element 2, conic |
| 5 | 3.6556 | 0.3879 | air | 4 in the patent, conic |
| 6 | -16.6572 | 0.5265 | 1.54 / 56.1 | 5 in the patent, element 3, conic |
| 7 | -5.4332 | 0.5539 | air | 6 in the patent, conic |
| 8 | 7.0915 | 0.5315 | 1.54 / 56.1 | 7 in the patent, element 4, conic |
| 9 | -4.511 | 0.5214 | air | 8 in the patent, conic |
| 10 | 9.5622 | 0.224 | 1.54 / 55.7 | 9 in the patent, element 5, conic |
| 11 | 1.1582 | 0.3309 | air | 10 in the patent, conic |
| 12 | infinity | 0.11 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.1964 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.1318 |
| 3 | 32.3832 |
| 4 | 36.1029 |
| 5 | 9.2164 |
| 6 | 72.2586 |
| 7 | 14.1959 |
| 8 | -0.0162 |
| 9 | 0.5055 |
| 10 | -64.7681 |
| 11 | -7.5811 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.54 | mm | 0.0283 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.43 | mm | 0.0834 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.53 | mm | 0.116 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.13 | mm | 0.041 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.48 | mm | 0.0198 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated -10.5241), `f_element3` (calculated 14.6903), `f_element4` (calculated
  5.18917). The patent means something else, or the number was misread.
