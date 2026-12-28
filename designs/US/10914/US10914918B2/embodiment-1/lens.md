# Miniature camera lens, 6 elements, 4.304 mm, f/1.9

- lens: US10914918B2/embodiment-1
- source: US10914918B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.304
- f_number: 1.9
- half_field_deg: 39.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.304 mm at f/1.9, with a half field of
39.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.215 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.284 | air | stop in the patent, stop |
| 2 | 2.028 | 0.429 | 1.68 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.407 | 0.075 | air | 2 in the patent, asphere |
| 4 | 5.097 | 0.52 | 1.711 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 44.798 | 0.045 | air | 4 in the patent, asphere |
| 6 | 6.439 | 0.248 | 1.674 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.616 | 0.245 | air | 6 in the patent, asphere |
| 8 | 10.083 | 0.412 | 1.524 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -10.369 | 0.384 | air | 8 in the patent, asphere |
| 10 | -3.96 | 0.479 | 1.708 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -9.134 | 0.341 | air | 10 in the patent, asphere |
| 12 | 1.113 | 0.685 | 1.532 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 0.991 | 0.591 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.586 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19167 | -1.252166E-02 | 4.459022E-03 | -1.3295997E-02 | 1.4261499E-02 | -1.0042808E-02 | 3.687779E-03 | -1.203411E-03 |
| 3 | 3.2258 | -2.766136E-02 | -4.5381434E-02 | 3.9277199E-02 | 5.856071E-03 | -1.3582853E-02 | 3.067688E-03 | -1.799456E-03 |
| 4 | -0.51292 | 1.4271317E-02 | -3.9841723E-02 | 6.508999E-03 | 4.4231255E-02 | -2.407196E-02 | -1.056512E-03 | -1.11251E-04 |
| 5 | 1186.5 | -1.2890238E-02 | 1.1248817E-02 | -1.2843314E-01 | 7.4607077E-02 | 1.4921667E-02 | -1.4660561E-02 | 3.68924E-04 |
| 6 | 12.185 | -1.1917672E-01 | 4.155058E-03 | -3.623555E-02 | -3.1450196E-02 | 8.7043661E-02 | -3.116046E-02 | 8.10292E-05 |
| 7 | -14.378 | -1.4957999E-02 | 4.1030165E-02 | -1.2642673E-01 | 1.9549813E-01 | -1.3068356E-01 | 3.2422676E-02 | 9.75405E-04 |
| 8 | -79.028 | -3.1119173E-02 | -9.778751E-03 | 7.252838E-02 | -5.8033481E-02 | -1.564103E-03 | 2.6588603E-02 | -1.2412889E-02 |
| 9 | 22.648 | -2.1270835E-02 | -6.5048865E-02 | 1.3016854E-01 | -9.7232246E-02 | 4.152131E-02 | -7.356195E-03 | -1.37153E-04 |
| 10 | -36.432 | 1.0840344E-01 | -2.9196007E-01 | 3.9493169E-01 | -4.3793548E-01 | 3.0511622E-01 | -1.1600694E-01 | 1.806232E-02 |
| 11 | -60.196 | -1.0222662E-01 | 2.0703453E-01 | -2.6252627E-01 | 1.7470033E-01 | -6.5169374E-02 | 1.27E-02 | -9.85E-04 |
| 12 | -6.1543 | -1.0222662E-01 | 2.9166032E-02 | -3.485213E-03 | 4.0252E-05 | 4.68E-05 | 2.76E-06 | -1.02E-06 |
| 13 | -4.7031 | -1.3208764E-01 | 1.6890819E-02 | -2.654042E-03 | 1.87763E-04 | 2.67E-06 | -7.99E-07 | -2.28E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.304 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
