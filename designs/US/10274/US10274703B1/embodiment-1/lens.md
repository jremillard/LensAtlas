# Miniature camera lens, 6 elements, 3.548 mm, f/2

- lens: US10274703B1/embodiment-1
- source: US10274703B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.548
- f_number: 2
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.548 mm at f/2, with a half field of 44.7
degrees.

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
- Half field: 44.705 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.749 | air | stop in the patent, stop |
| 2 | 2.287 | 0.581 | 1.535 / 39.2 | 1 in the patent, element 1, asphere |
| 3 | 3.49 | 0.025 | air | 2 in the patent, asphere |
| 4 | 2.198 | 0.306 | 1.514 / 70 | 3 in the patent, element 2, asphere |
| 5 | 4.598 | 0.336 | air | 4 in the patent, asphere |
| 6 | -45.331 | 0.303 | 1.7109 / 22.82 | 5 in the patent, element 3, asphere |
| 7 | -16.14 | 0.157 | air | 6 in the patent, asphere |
| 8 | -2.71 | 0.689 | 1.53 / 70 | 7 in the patent, element 4, asphere |
| 9 | -1.685 | 0.137 | air | 8 in the patent, asphere |
| 10 | -5.591 | 0.329 | 1.7099 / 25 | 9 in the patent, element 5, asphere |
| 11 | -7.689 | 0.212 | air | 10 in the patent, asphere |
| 12 | 2.048 | 0.676 | 1.64 / 25.95 | 11 in the patent, element 6, asphere |
| 13 | 1.369 | 0.553 | air | 12 in the patent, asphere |
| 14 | infinity | 0.171 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.528 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.30241 | -1.7392262E-02 | 6.186151E-03 | -1.86659E-02 | 1.3732927E-02 | -6.981671E-03 | 1.636419E-03 | 1.37E-04 |
| 3 | -2.0279 | -8.6851611E-02 | 3.0159553E-02 | 1.6742771E-02 | -3.623568E-03 | -1.3726056E-02 | 1.2481794E-02 | -1.4739E-03 |
| 4 | -8.58 | -1.4724063E-02 | -2.2250767E-02 | 4.1589149E-02 | 7.1406606E-02 | -8.1094207E-02 | 9.062228E-03 | -3.8627779E-02 |
| 5 | 15.292 | -4.7422328E-02 | -7.0328139E-02 | -2.7508232E-02 | 9.2006997E-02 | -2.2505596E-02 | -8.977458E-03 | -1.4972794E-01 |
| 6 | -27791 | -5.8083527E-02 | -6.1196907E-02 | -8.6603619E-02 | -1.8697997E-02 | 3.2049306E-02 | 1.6980925E-02 | 1.1733091E-02 |
| 7 | 104.45 | -3.3884994E-02 | 6.5243071E-02 | -1.5619084E-01 | 1.7134849E-01 | -9.3919623E-02 | 2.0598927E-02 | 3.88966E-04 |
| 8 | 2.4668 | 1.5461288E-02 | 6.1232225E-02 | 6.6131508E-02 | -6.2685342E-02 | -1.2602405E-02 | 2.42E-02 | -5.56E-03 |
| 9 | -0.23304 | -1.560959E-03 | -7.6526047E-02 | 1.2970176E-01 | -1.0038542E-01 | 4.0201012E-02 | -4.93E-03 | 1.61E-05 |
| 10 | -7.5174 | 7.5694913E-02 | -2.1975967E-01 | 3.7452483E-01 | -4.5177179E-01 | 3.09E-01 | -1.11E-01 | 1.61E-02 |
| 11 | -15.07 | -1.0061442E-01 | 2.2239437E-01 | -2.7136247E-01 | 1.76E-01 | -6.47E-02 | 1.26E-02 | -1.02E-03 |
| 12 | -26.829 | -1.0061442E-01 | 3.3208944E-02 | -2.345731E-03 | -2.08949E-04 | 2.00708E-05 | 7.69E-06 | -1.16E-06 |
| 13 | -8.5104 | -1.3827528E-01 | 1.754581E-02 | -3.292377E-03 | 3.39E-04 | -1.85E-05 | 3.73E-07 | -4.01E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.548 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.705 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
