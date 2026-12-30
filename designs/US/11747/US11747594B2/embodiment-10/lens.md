# Miniature camera lens, 7 elements, 7.2 mm

- lens: US11747594B2/embodiment-10
- source: US11747594B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: not given
- half_field_deg: 25.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.2 mm, with a half field
of 25.3 degrees.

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
- Half field: 25.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5136 | air | 0 in the patent, stop |
| 2 | 1.7466 | 0.7641 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 67.8628 | 0.02 | air | 2 in the patent, asphere |
| 4 | 10.5869 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.8429 | 0.5196 | air | 4 in the patent, asphere |
| 6 | 4.934 | 0.2692 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | 8.3135 | 0.6815 | air | 6 in the patent, asphere |
| 8 | -2.9537 | 0.2037 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -5.9596 | 0.2886 | air | 8 in the patent, asphere |
| 10 | -10.82 | 0.22 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -8.1677 | 0.261 | air | 10 in the patent, asphere |
| 12 | -2.6803 | 0.3319 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -2.5201 | 1.1069 | air | 12 in the patent, asphere |
| 14 | -1.9023 | 0.4835 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -4.5546 | 0.7173 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.1226 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.0762 | -0.0018946 | -0.000834 | 0.0006602 | -0.00071523 |
| 3 | 25 | 0.0010631 | 0.0001064 | -6.02e-05 | 0.00054177 |
| 4 | 10.7039 | 7.6041e-05 | 0.0019828 | 0.0019008 | 0.00015727 |
| 5 | 3.9518 | -0.0021821 | 0.0048587 | 0.0027304 | 0.00089837 |
| 6 | 12.9603 | -0.018533 | 0.0023804 | 0.0022367 | 0.0023106 |
| 7 | -30 | -0.012573 | -0.000908 | -0.000812 | 0.0017941 |
| 8 | 5.1477 | 0.033862 | -0.007742 | 0.0038802 | -0.003416 |
| 9 | -16.558 | -0.00022193 | -0.005733 | -0.001924 | -9.4694e-05 |
| 10 | 25 | -0.081342 | -0.020436 | -0.011545 | 0.0015771 |
| 11 | 21.616 | -0.029546 | -0.00716 | 7.353e-05 | -5.0656e-05 |
| 12 | -0.2992 | 0.015292 | 0.0002545 | -0.002464 | -0.00086741 |
| 13 | 0.399 | 0.028771 | -0.006249 | 0.0003296 | 0.00026145 |
| 14 | -4.2678 | -0.0017218 | 0.0005101 | 0.0002252 | -3.0831e-05 |
| 15 | 1.6992 | 0.0049621 | -0.001315 | 7.472e-05 | 5.8529e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.13 | printed | lens table of Embodiment 10 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | lens table of Embodiment 10 in text.md |
| f_element6 | focal length of element 6 in air |  | 36.52 | mm | 0.292 | printed | lens table of Embodiment 10 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.91 | mm | 0.0473 | printed | lens table of Embodiment 10 in text.md |
| f_element7 | focal length of element 7 in air |  | -6.5 | mm | 0.052 | printed | lens table of Embodiment 10 in text.md |
| f_element3 | focal length of element 3 in air |  | 18.43 | mm | 0.147 | printed | lens table of Embodiment 10 in text.md |
| f_element4 | focal length of element 4 in air |  | -10.99 | mm | 0.0879 | printed | lens table of Embodiment 10 in text.md |
| f_element5 | focal length of element 5 in air |  | 59.3 | mm | 0.474 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.09 mm and the patent prints 7.20. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding, the same for all
  lenses of this maker in the collection part, every printed focal length follows within about 0.2
  %.
