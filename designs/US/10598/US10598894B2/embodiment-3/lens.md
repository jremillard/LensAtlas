# Miniature camera lens, 7 elements, 3.895 mm, f/2.05

- lens: US10598894B2/embodiment-3
- source: US10598894B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.895
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.895 mm at f/2.05, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop in the patent, stop |
| 2 | 27.2624 | 0.18 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.8054 | 0.14 | air | 2 in the patent, asphere |
| 4 | 2.7601 | 0.611 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -9.8086 | 0.03 | air | 4 in the patent, asphere |
| 6 | 1.7095 | 0.304 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.4206 | 0.881 | air | 6 in the patent, asphere |
| 8 | 14.1437 | 0.32 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.4638 | 0.351 | air | 8 in the patent, asphere |
| 10 | -7.7146 | 1.049 | 1.729 / 54.04 | 9 in the patent, element 5, asphere |
| 11 | -1.1159 | 0.02 | air | 10 in the patent, asphere |
| 12 | 8.45 | 0.174 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 3.2771 | 0.2 | air | 12 in the patent, asphere |
| 14 | 5.5772 | 0.22 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.0746 | 1.154 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.468 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3498.9 | -3.8798E-02 | 1.8294E-02 | 1.1962E-02 | -2.5655E-03 | -6.2564E-03 | 2.5841E-03 | 0 |
| 3 | -11.077 | -2.8363E-02 | 5.6588E-03 | 2.0841E-02 | 1.7578E-02 | -1.4284E-02 | 8.177E-03 | 0 |
| 4 | -3.0848 | -3.0511E-02 | -6.7467E-02 | 9.1228E-03 | 1.7736E-02 | 8.1016E-03 | -1.08E-02 | 0 |
| 5 | 73.025 | -7.1908E-02 | -2.5849E-02 | 6.6742E-03 | 8.9617E-03 | -3.0642E-03 | -6.0309E-03 | 2.3928E-03 |
| 6 | 0 | -2.1809E-02 | 9.6141E-03 | 1.763E-03 | 1.0185E-03 | 3.4579E-03 | -8.6613E-04 | -2.9985E-04 |
| 7 | 0 | 3.8226E-02 | -1.8189E-02 | 6.3346E-03 | 3.1789E-03 | -9.4332E-04 | 2.3328E-03 | -9.4084E-04 |
| 8 | -375.53 | -1.2036E-01 | -1.8627E-02 | -1.6089E-02 | 8.7383E-03 | 6.2207E-03 | 3.2199E-04 | -2.5139E-03 |
| 9 | 8.1778 | -7.3643E-02 | -3.2819E-03 | 1.4871E-03 | -8.9887E-04 | 1.6899E-04 | 0 | 0 |
| 10 | -27.48 | -1.7637E-05 | 1.8023E-02 | -8.119E-03 | 5.0689E-05 | 3.2134E-04 | 0 | 0 |
| 11 | -4.1191 | -6.557E-02 | 2.0397E-02 | -2.511E-03 | 3.4544E-04 | 0 | 0 | 0 |
| 12 | 9.5616 | -1.7707E-02 | 2.3129E-03 | 2.03E-04 | -4.5283E-05 | 0 | 0 | 0 |
| 13 | -1.9151 | -3.7549E-03 | -2.237E-04 | -1.0596E-05 | 1.4854E-06 | 0 | 0 | 0 |
| 14 | -1.3987 | -1.7703E-04 | -1.2142E-04 | 2.6228E-06 | -1.9262E-06 | 0 | 0 | 0 |
| 15 | -5.969 | -8.902E-03 | 2.0306E-03 | -2.1207E-04 | 1.0549E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.895 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.629 | mm | 0.037 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.012 | mm | 0.0321 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.323 | mm | 0.0586 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.757 | mm | 0.0781 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.671 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.088 | mm | 0.0807 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.522 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.9935 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -4.67224), `f_element3` (calculated 7.39815),
  `f_element4` (calculated -9.84658): the patent's table of focal lengths is about 1% off the value
  from the element's own radii, thickness and index.
