# Zoom lens, 5 elements, 4.043 to 19.609 mm

- lens: US8208207B2/table-1
- source: US8208207B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.043 to 19.609
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 5 elements and 10
aspheric surfaces. The focal length is 4.043 to 19.609 mm. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.043 | not given | not given | 12.867 | 2.671 | 2.73 | 0.586836 |
| 2 | 11.961 | not given | not given | 2.787 | 11.88 | 1.975 | 0.577658 |
| 3 | 19.609 | not given | not given | 0.676 | 19.802 | 1.65 | 0.565837 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99.817 | 0.653 | 1.80139 / 45.5 | element 1, asphere |
| 2 | 5.592 | 1.623 | air | asphere |
| 3 | 8.881 | 1.413 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 14.522 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop |
| 6 | 3.531 | 2.163 | 1.61881 / 63.8 | element 3, asphere |
| 7 | -19.275 | 0.156 | air | asphere |
| 8 | 4.911 | 0.65 | 1.84666 / 23.8 | element 4, asphere |
| 9 | 2.542 | d9 | air | asphere |
| 10 | -187.726 | 1.516 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -8.864 | d11 | air | asphere |
| 12 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.51 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.15E-03 | -3.445E-05 | 3.067E-07 | 0 |
| 2 | 0 | 7.822E-05 | 6.137E-05 | -3.078E-06 | 0 |
| 3 | 0 | -1.709E-03 | 6.876E-05 | -2.105E-07 | 0 |
| 4 | 0 | -1.539E-03 | 6.483E-05 | -3.518E-06 | 4.908E-08 |
| 6 | 0 | -2.708E-04 | 7.621E-05 | 8.973E-06 | -2.541E-07 |
| 7 | 0 | 4.792E-03 | -7.778E-05 | -3.044E-05 | -1.369E-06 |
| 8 | 0 | -7.574E-03 | 8.447E-04 | -2.67E-04 | 1.269E-06 |
| 9 | 0 | -1.3E-02 | 1.876E-03 | -6.454E-04 | 5.676E-05 |
| 10 | 0 | -2.907E-05 | 2.663E-05 | -1.671E-06 | -9.392E-08 |
| 11 | 0 | 4.846E-04 | 2.346E-05 | -2.254E-06 | -5.106E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.043 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.961 | mm | 0.0478 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.609 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0098 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 0.577658), `bf_3` (calculated 0.565837). The patent means something else, or the
  number was misread.
