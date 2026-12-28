# Miniature camera lens, 6 elements, 5.68 mm, f/1.35

- lens: US9977224B2/embodiment-4
- source: US9977224B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.68
- f_number: 1.35
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.68 mm at f/1.35, with a half field of 23.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.351 | 1.8 | 1.535 / 55.8 | element 1, asphere |
| 2 | 35.282 | 0.14 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 46.729 | 0.201 | 1.671 / 19.5 | element 2, asphere |
| 5 | 4.288 | 0.038 | air | asphere |
| 6 | 2.3 | 0.596 | 1.535 / 55.8 | element 3, asphere |
| 7 | 3.87 | 0.913 | air | asphere |
| 8 | -56.464 | 0.435 | 1.639 / 23.3 | element 4, asphere |
| 9 | -4.286 | 0.059 | air | asphere |
| 10 | -2.493 | 0.382 | 1.583 / 30.2 | element 5, asphere |
| 11 | 56.685 | 0.068 | air | asphere |
| 12 | 8.312 | 1.2 | 1.671 / 19.5 | element 6, asphere |
| 13 | 6.302 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.319 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5666 | 1.1781E-02 | -7.044E-04 | 6.198E-04 | -2.0817E-04 | 1.6088E-05 | 0 | 0 |
| 2 | -90 | 5.7135E-02 | -5.4412E-02 | 2.0254E-02 | -3.5311E-03 | 2.4013E-04 | 0 | 0 |
| 4 | 49.328 | 2.2805E-01 | -2.1981E-01 | 9.6342E-02 | -1.8724E-02 | 1.3247E-03 | 0 | 0 |
| 5 | -38.84 | 3.2012E-01 | -2.3656E-01 | 2.3409E-02 | 3.9435E-02 | -1.0196E-02 | 0 | 0 |
| 6 | -15.353 | 1.8326E-01 | -6.3462E-02 | -8.3611E-02 | 7.3259E-02 | -1.5091E-02 | 0 | 0 |
| 7 | -24.132 | 1.8248E-02 | 2.0668E-02 | -4.4918E-02 | 2.746E-02 | -6.3058E-03 | 0 | 0 |
| 8 | -90 | -9.8262E-02 | 8.0799E-02 | -1.7495E-01 | 1.5258E-01 | -8.3638E-02 | 1.9593E-02 | 0 |
| 9 | -42.868 | -2.821E-01 | 3.112E-01 | -3.3162E-01 | 2.5187E-01 | -1.1358E-01 | 2.1274E-02 | 0 |
| 10 | -2.5547 | -1.621E-01 | 2.2536E-01 | -2.2682E-01 | 1.7312E-01 | -7.7817E-02 | 1.3705E-02 | 0 |
| 11 | 90 | -2.2748E-02 | 3.7134E-03 | 4.3273E-03 | -6.3985E-03 | 2.1526E-03 | -2.3597E-04 | 0 |
| 12 | -90 | -4.5448E-02 | -2.0795E-02 | 4.9507E-02 | -3.4248E-02 | 1.1691E-02 | -1.9831E-03 | 1.3288E-04 |
| 13 | 5.0209 | -3.5277E-02 | -1.0048E-03 | 3.3662E-03 | -1.3496E-03 | 2.4948E-04 | -2.1771E-05 | 6.3308E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.05 | mm | 0.0564 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.36 | mm | 0.0749 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.24 | mm | 0.0579 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.08 | mm | 0.0326 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -51.08 | mm | 0.409 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
