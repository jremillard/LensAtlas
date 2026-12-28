# Miniature camera lens, 6 elements, 8.12 mm, f/1.67

- lens: US10782505B2/embodiment-9
- source: US10782505B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.12
- f_number: 1.67
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 8.12 mm at f/1.67, with a half field of 20.5 degrees.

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
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.287 | air | stop |
| 2 | 2.76 | 1.636 | 1.545 / 56 | element 1, asphere |
| 3 | 22.008 | 0.073 | air | asphere |
| 4 | 8.208 | 0.75 | 1.545 / 56 | element 2, asphere |
| 5 | -44.393 | 0.134 | air | asphere |
| 6 | 70.828 | 0.23 | 1.688 / 18.7 | element 3, asphere |
| 7 | 4.531 | 0.748 | air | asphere |
| 8 | -5.518 | 0.37 | 1.544 / 56 | element 4, asphere |
| 9 | -5.883 | 0.344 | air | asphere |
| 10 | -5.651 | 1.446 | 1.688 / 18.7 | element 5, asphere |
| 11 | -4.702 | 0.448 | air | asphere |
| 12 | 143.447 | 0.787 | 1.544 / 56 | element 6, asphere |
| 13 | 4.52 | 0.386 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 1.093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.32545 | 5.5528E-04 | 1.9511E-04 | 1.1289E-05 | -2.2263E-05 | 6.195E-06 | -6.0889E-07 | 0 |
| 3 | 17.947 | 6.2277E-03 | -4.5016E-03 | 4.5683E-04 | 2.4827E-04 | -7.2065E-05 | 5.867E-06 | 0 |
| 4 | -3.1282 | 8.7688E-03 | -5.4233E-03 | -1.2898E-03 | 1.1226E-03 | -2.3554E-04 | 1.7714E-05 | 0 |
| 5 | -3.7429 | 8.2088E-03 | -9.6198E-03 | 3.4939E-03 | -5.9667E-04 | 3.3219E-05 | 1.9009E-06 | 0 |
| 6 | -61.72 | -6.7152E-03 | 1.5158E-02 | -4.8814E-03 | 7.4927E-04 | -5.9472E-05 | 1.3205E-06 | 0 |
| 7 | -30.457 | 2.8981E-02 | 2.8445E-03 | 4.9034E-03 | -2.9957E-03 | 7.3101E-04 | 0 | 0 |
| 8 | 2.6604 | -1.0569E-02 | 1.9728E-02 | -6.1329E-03 | 3.7425E-04 | 3.9614E-04 | -5.3833E-05 | 0 |
| 9 | 9.996 | -1.5158E-03 | 2.1582E-02 | -1.2856E-02 | 3.7666E-03 | -6.5471E-04 | 6.916E-05 | 0 |
| 10 | 8.7261 | -6.6504E-03 | 6.2336E-03 | -9.0677E-03 | 3.9137E-03 | -1.2324E-03 | 1.5987E-04 | 0 |
| 11 | -2.2827 | -1.9464E-02 | 1.149E-02 | -6.697E-03 | 2.2048E-03 | -4.8028E-04 | 6.2245E-05 | -3.478E-06 |
| 12 | -8.0953 | -8.1132E-02 | 3.4348E-02 | -1.3971E-02 | 4.082E-03 | -8.3603E-04 | 1.0273E-04 | -5.5572E-06 |
| 13 | -26.636 | -3.7519E-02 | 9.728E-03 | -2.5868E-03 | 4.704E-04 | -5.6368E-05 | 3.9569E-06 | -1.2328E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.12 | mm | 0.0325 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.78 | mm | 0.102 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.05 | mm | 0.0564 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -254.33 | mm | 2.03 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 25.12 | mm | 0.201 | printed | TABLE-US-00032 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.6 | mm | 0.0688 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
