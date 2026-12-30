# Miniature camera lens, 6 elements, 5.903 mm, f/1.9

- lens: US9829679B2/embodiment-3
- source: US9829679B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.903
- f_number: 1.9
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.903 mm at
f/1.9, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 8.488624861 | 1.3 | 1.544 / 55.96 | element 1, asphere |
| 3 | -6.852713513 | 0 | air | asphere |
| 4 | infinity | 0.206 | air |  |
| 5 | 7.325343525 | 0.3 | 1.642 / 22.46 | element 2, asphere |
| 6 | 3.285499885 | 0.473 | air | asphere |
| 7 | 7.220255188 | 1.162 | 1.544 / 55.96 | element 3, asphere |
| 8 | 305.205 | 0.453 | air | asphere |
| 9 | -3.005750366 | 1.131 | 1.544 / 55.96 | element 4, asphere |
| 10 | -4.361067535 | 0.025 | air | asphere |
| 11 | 6.348885088 | 0.68 | 1.584 / 29.88 | element 5, asphere |
| 12 | -2.977022761 | 0.209 | air | asphere |
| 13 | 11.74164183 | 1.117 | 1.642 / 22.46 | element 6, asphere |
| 14 | 1.923425401 | 0.772 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.13 |  |
| 16 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 19.88964 | -4.389285E-03 | -1.019225E-02 | 1.057971E-02 | -7.502058E-03 | 2.823289E-03 | -5.453225E-04 | 3.757486E-05 |
| 3 | -5.691422 | -1.076361E-02 | 3.766392E-03 | -4.305212E-03 | 1.381834E-03 | -2.477427E-04 | 2.644413E-05 | -2.306551E-06 |
| 5 | 8.409697 | -6.201521E-02 | 2.912899E-02 | -1.922216E-02 | 8.10536E-03 | -2.489938E-03 | 4.574517E-04 | -3.626002E-05 |
| 6 | 0.5393334 | -7.171917E-02 | 2.614006E-02 | -1.141198E-02 | 2.974907E-03 | -5.17762E-04 | 6.040088E-05 | -3.423159E-06 |
| 7 | -16.27552 | -1.444273E-02 | 2.699065E-04 | -7.441999E-04 | 9.385217E-05 | 3.883673E-05 | -7.373304E-06 | 3.414247E-07 |
| 8 | -0.0001802908 | 6.956247E-03 | -1.917305E-02 | 9.958992E-03 | -2.967654E-03 | 4.720149E-04 | -3.707166E-05 | 1.149031E-06 |
| 9 | -0.1077835 | 4.85258E-02 | -5.060293E-02 | 2.733693E-02 | -7.519023E-03 | 1.112085E-03 | -8.355826E-05 | 2.505886E-06 |
| 10 | -24.71856 | -1.596116E-01 | 7.782915E-02 | -2.54886E-02 | 5.789929E-03 | -8.216869E-04 | 6.389045E-05 | -2.050156E-06 |
| 11 | 2.53365 | -1.208191E-01 | 6.107873E-02 | -1.945542E-02 | 3.845662E-03 | -4.643019E-04 | 3.093989E-05 | -8.597551E-07 |
| 12 | -0.1070255 | 8.661858E-02 | -3.676763E-02 | 9.084662E-03 | -1.364045E-03 | 1.273213E-04 | -7.007254E-06 | 1.865574E-07 |
| 13 | -89.9808 | 4.31325E-02 | -2.521738E-02 | 6.059937E-03 | -8.348822E-04 | 6.755965E-05 | -2.994242E-06 | 5.649823E-08 |
| 14 | -3.332659 | -1.375647E-02 | 1.05645E-03 | 1.020157E-06 | -8.490673E-06 | 7.302147E-07 | -2.630087E-08 | 3.5826E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.903 | mm | 0.0236 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.162 | mm | 0.0573 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.476 | mm | 0.0758 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.531 | mm | 0.108 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -25.124 | mm | 0.201 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.546 | mm | 0.0284 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.718 | mm | 0.0297 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -9.5571), `f_element6` (calculated -3.74971): printed
  focal length is at the 555 nm reference wavelength, the indices are d-line values.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
- **Corrected misprint:** the aspheric term A4 of surface 2 is -4.389285E-03, not -1.389285E-03; one
  digit is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 1.6, 2.3, 3.5, 7.1 micrometers (rms radius); with the printed value they are 74,
  86, 103, 158. No other single wrong digit, sign or power of ten in the table does as well, and the
  printed focal lengths don't depend on this value.
