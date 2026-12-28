# Wide-angle lens, 5 elements, 3.158 mm, f/1.6

- lens: US9588319B2/embodiment-3
- source: US9588319B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.158
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.158 mm at
f/1.6, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.04681 | 0.344577 | 1.565 / 58 | element 1, asphere |
| 2 | -54.5748 | -0.07227 | air | asphere |
| 3 | infinity | 0.731193 | air | stop |
| 4 | -0.93396 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.02779 | 0.05 | air | asphere |
| 6 | 5.88999 | 1.790411 | 1.565 / 58 | element 3, asphere |
| 7 | -1.99854 | 0.638767 | air | asphere |
| 8 | -1.66649 | 0.216342 | 1.607 / 26.6 | element 4, asphere |
| 9 | -7.97137 | 0.05 | air | asphere |
| 10 | 1.70739 | 0.3669 | 1.65 / 21.4 | element 5, asphere |
| 11 | 1.6043 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.207879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.238904 | -3.29715E-02 | 1.82268E-03 | -3.40162E-02 | 4.29664E-03 | -1.08137E-03 | -5.7106E-03 |
| 2 | 48.919619 | -3.02938E-02 | -4.53901E-02 | 7.51133E-03 | -3.87139E-03 | -9.11669E-03 | 1.07261E-03 |
| 4 | -1.4462 | -6.98952E-02 | 2.34209E-02 | 1.94956E-02 | 5.25804E-02 | 2.95662E-03 | -3.07039E-02 |
| 5 | -1.789056 | -8.5735E-02 | 1.91796E-02 | 5.98743E-02 | 9.80683E-03 | -9.1998E-03 | -4.59178E-03 |
| 6 | -45.823909 | -1.87062E-02 | 8.8774E-03 | -4.2216E-03 | -1.13097E-03 | 1.16762E-03 | -1.83435E-04 |
| 7 | -0.72791 | -3.88224E-02 | 6.7996E-03 | 1.61456E-03 | -5.84959E-04 | -2.36175E-04 | 6.24073E-05 |
| 8 | -0.294262 | 2.66636E-03 | 1.48594E-02 | -7.14023E-04 | -4.25278E-04 | -5.10526E-05 | 4.11471E-05 |
| 9 | -43.074695 | 1.27939E-02 | -1.1442E-03 | -1.35964E-05 | 6.45621E-06 | 3.34011E-07 | -6.75687E-08 |
| 10 | -26.084967 | -1.01793E-02 | 5.00008E-04 | -6.48475E-05 | 2.10752E-05 | -1.81817E-06 | 4.49871E-08 |
| 11 | -21.097793 | -3.97075E-03 | -3.30948E-04 | 7.98974E-06 | 2.76445E-06 | -6.29752E-08 | -1.68263E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1583 | mm | 0.0126 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.66128 | mm | 0.0533 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100.04 | mm | 0.8 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.86829 | mm | 0.0229 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.49325 | mm | 0.0279 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 99.0786 | mm | 0.793 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element2` (calculated -98.1771), `f_element5` (calculated 101.676): nearly
  powerless meniscus (two large terms cancel), so the focal length is very sensitive to
  rounding/index; calc differs about 2-3%.
