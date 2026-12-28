# Miniature camera lens, 7 elements, 3.836 mm, f/2.2

- lens: US10451850B2/embodiment-1
- source: US10451850B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.836
- f_number: 2.2
- half_field_deg: 38.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.836 mm at f/2.2, with a half field of
38.42 degrees.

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
- Half field: 38.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 42.756 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 16.033 | 0.048 | air | 2 in the patent, asphere |
| 4 | 2.567 | 0.42 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -11.085 | 0.03 | air | 4 in the patent, asphere |
| 6 | 4.807 | 0.209 | 1.9459 / 17.98 | 5 in the patent, element 3, asphere |
| 7 | 3.833 | 0.567 | air | 6 in the patent, asphere |
| 8 | 8.12 | 0.458 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.266 | 0.32 | air | 8 in the patent, asphere |
| 10 | -3.414 | 0.913 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -0.845 | 0.02 | air | 10 in the patent, asphere |
| 12 | -6.52 | 0.2 | 1.5251 / 56.28 | 11 in the patent, element 6, asphere |
| 13 | 7.344 | 0.158 | air | 12 in the patent, asphere |
| 14 | 2.623 | 0.597 | 1.7292 / 54.67 | 13 in the patent, element 7, asphere |
| 15 | 1.047 | 0.696 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 101.82 | -5.015E-02 | -4.0337E-03 | 7.221E-02 | -2.2985E-02 | -4.6899E-02 | 6.6372E-02 | -3.2188E-02 |
| 3 | -112.49 | -8.3936E-02 | -1.7498E-02 | 2.4949E-01 | -2.0397E-01 | 1.7282E-02 | 9.7876E-02 | -6.2775E-02 |
| 4 | -11.344 | 2.1204E-02 | -1.725E-01 | 2.1908E-01 | -7.557E-02 | -9.2855E-02 | 7.6478E-02 | -4.0525E-02 |
| 5 | 77.494 | -7.0185E-03 | -1.9403E-01 | 1.7971E-01 | -2.3965E-02 | -1.2703E-01 | 8.2706E-02 | -1.7753E-02 |
| 6 | 0 | -4.3584E-02 | 6.5305E-02 | -1.9913E-02 | -5.7626E-02 | 3.9408E-02 | -3.2854E-02 | 2.5059E-02 |
| 7 | 0 | -8.1077E-02 | 1.3501E-01 | -1.3356E-01 | -3.6627E-03 | 3.9133E-02 | -4.2781E-02 | 2.3825E-02 |
| 8 | -109.25 | -1.449E-01 | -1.5594E-02 | -2.6779E-02 | 2.2547E-02 | 9.9892E-03 | -3.0695E-02 | 1.0719E-03 |
| 9 | 4.9499 | -1.0341E-01 | 1.5501E-03 | 2.9812E-03 | 8.0634E-04 | 1.5557E-03 | -1.6402E-03 | 3.3388E-04 |
| 10 | 1.174 | 1.4717E-02 | 2.1543E-02 | -9.9099E-03 | -8.6218E-05 | 1.2913E-03 | 3.2746E-04 | -3.3261E-04 |
| 11 | -2.8267 | -8.2752E-02 | 3.3156E-02 | -5.6511E-04 | -3.65E-04 | -6.0476E-05 | -8.0307E-06 | -1.5269E-06 |
| 12 | -104.98 | 1.5268E-02 | -9.041E-04 | -1.8593E-04 | -1.9543E-04 | 2.8314E-05 | 6.8994E-06 | -8.7996E-07 |
| 13 | 2.8165 | -4.5089E-03 | 3.2396E-04 | -2.1923E-05 | 5.097E-06 | 1.6651E-06 | 4.1923E-08 | -4.0098E-08 |
| 14 | -10.184 | -1.5098E-02 | -4.5766E-04 | 8.0409E-05 | 1.5297E-05 | 2.212E-06 | -2.3672E-07 | -2.7976E-08 |
| 15 | -6.1516 | -2.1329E-02 | 2.6606E-03 | -3.8996E-04 | 3.8993E-05 | -2.8838E-06 | -3.1979E-08 | 1.2326E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.836 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.974 | mm | 0.304 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.857 | mm | 0.0309 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.115 | mm | 0.177 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.937 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.86 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.523 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.836 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.42 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -38.3281), `f_element3` (calculated -22.328),
  `f_element4` (calculated -14.0601): the high-dispersion element comes out about 1% stronger than
  printed, as if the patent computed it at another wavelength (about 555 nm) than the d-line index.
