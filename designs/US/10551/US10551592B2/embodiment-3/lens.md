# Miniature camera lens, 6 elements, 4.411 mm, f/2.2

- lens: US10551592B2/embodiment-3
- source: US10551592B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.411
- f_number: 2.2
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.411 mm at f/2.2, with a half field of
41.1 degrees.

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
- Half field: 41.105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 1.993 | 0.514 | 1.603 / 65.44 | 1 in the patent, element 1, asphere |
| 3 | 28.969 | 0.046 | air | 2 in the patent, asphere |
| 4 | 6.075 | 0.23 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.136 | 0.371 | air | 4 in the patent, asphere |
| 6 | -4.979 | 0.23 | 1.859 / 22.73 | 5 in the patent, element 3, asphere |
| 7 | -7.271 | 0.226 | air | 6 in the patent, asphere |
| 8 | 119.046 | 0.519 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -18.777 | 0.572 | air | 8 in the patent, asphere |
| 10 | 19.529 | 0.565 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.304 | 0.831 | air | 10 in the patent, asphere |
| 12 | -1.683 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 7.173 | 0.134 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.3564E-03 | 6.1971E-03 | -2.0694E-02 | 7.4582E-03 | 6.4695E-03 | -5.1908E-03 | 0 |
| 3 | 0 | 2.2825E-02 | -2.8683E-02 | 6.0479E-03 | 8.304E-03 | 7.1483E-03 | -3.6621E-03 | -3.2024E-03 |
| 4 | 10.412 | -1.0006E-03 | -2.2453E-02 | 1.7883E-02 | 1.5787E-02 | 2.4579E-04 | -2.9443E-03 | -1.8367E-03 |
| 5 | 0 | -4.038E-02 | -7.2586E-03 | -4.2222E-03 | 1.068E-03 | 6.8641E-03 | 4.9981E-03 | -4.0689E-03 |
| 6 | 15.423 | -1.8211E-02 | 4.6284E-02 | -1.4049E-02 | 1.4166E-03 | 1.2805E-03 | 7.81E-05 | 2.1328E-03 |
| 7 | 32.603 | -4.4335E-04 | 6.4141E-02 | 1.6942E-02 | -1.4338E-02 | 3.986E-03 | -3.2571E-03 | 2.0581E-03 |
| 8 | 0 | -8.0187E-02 | 3.7429E-02 | -1.0842E-03 | -4.9808E-04 | 3.3626E-04 | -5.7462E-04 | 2.0527E-04 |
| 9 | 0 | -8.3153E-02 | 7.638E-03 | -3.9577E-03 | 2.4369E-03 | -7.2882E-04 | 2.0518E-05 | 1.3371E-04 |
| 10 | -264.06 | -1.8412E-02 | 1.7968E-03 | -2.7357E-03 | 3.456E-04 | -7.0819E-07 | 1.1289E-06 | 6.4211E-07 |
| 11 | -0.28542 | 3.3957E-02 | 2.907E-03 | -1.9968E-03 | 2.6451E-04 | 3.1785E-06 | 1.5099E-07 | -4.333E-07 |
| 12 | -3.7723 | -3.8754E-02 | 6.7613E-03 | 1.8162E-04 | -6.0782E-05 | -6.0171E-06 | 1.1092E-06 | -5.6538E-08 |
| 13 | 4.186 | -2.868E-02 | 3.0943E-03 | -2.595E-04 | 1.0698E-05 | -5.0497E-06 | 7.9317E-07 | -3.8422E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.411 | mm | 0.0176 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.105 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
