# Wide-angle lens, 6 elements, 2.67 mm, f/2.3

- lens: US10670833B2/embodiment-7
- source: US10670833B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.67
- f_number: 2.3
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
2.67 mm at f/2.3, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.318 | 1.921 | 1.545 / 56 | element 1, asphere |
| 2 | 2.521 | 2.099 | air | asphere |
| 3 | -32.385 | 3.661 | 1.614 / 26 | element 2, asphere |
| 4 | -5.033 | 0.046 | air | asphere |
| 5 | infinity | 0.185 | air | stop |
| 6 | 8.196 | 0.686 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.471 | 0.444 | air | asphere |
| 8 | 5.879 | 1.095 | 1.534 / 55.9 | element 4, asphere |
| 9 | 11.385 | 0.403 | air | asphere |
| 10 | 2.591 | 2.657 | 1.614 / 26 | element 5, asphere |
| 11 | -2.41 | 0.531 | air | asphere |
| 12 | -1.093 | 1.652 | 1.559 / 40.4 | element 6, asphere |
| 13 | -1.956 | 0.6 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0183 | -3.0922E-04 | -1.6098E-06 | 8.9513E-08 | 6.0651E-09 | 0 | 0 | 0 |
| 2 | 0.0057591 | -1.9798E-03 | -1.0353E-04 | -4.2122E-05 | -1.3287E-06 | 0 | 0 | 0 |
| 3 | 50.795 | 1.4769E-03 | -1.4504E-04 | -2.5422E-06 | -2.4949E-06 | 0 | 0 | 0 |
| 4 | 0.74506 | 1.5252E-04 | -1.3917E-04 | -3.3958E-04 | -3.5024E-04 | 0 | 0 | 0 |
| 6 | -26.369 | -3.0602E-02 | 2.7819E-03 | -9.1288E-06 | -2.1741E-04 | 0 | 0 | 0 |
| 7 | 1.9738 | -5.5974E-02 | 1.0696E-02 | -4.7925E-03 | 2.0065E-03 | -4.9555E-04 | 3.7819E-05 | 0 |
| 8 | -54.009 | 4.9298E-03 | -5.6101E-03 | 1.1513E-03 | 5.1666E-04 | -1.7499E-04 | 1.4025E-05 | 0 |
| 9 | 22.771 | -6.695E-02 | 2.0337E-02 | -6.7849E-03 | 1.5563E-03 | -1.7027E-04 | 5.9987E-06 | 0 |
| 10 | -7.5273 | 8.3077E-03 | -9.3158E-03 | 3.5232E-03 | -7.9571E-04 | 1.1301E-04 | -7.3605E-06 | 0 |
| 11 | -0.42779 | 5.0978E-02 | -1.801E-02 | 2.8901E-03 | 1.1174E-04 | -8.5412E-05 | 8.5415E-06 | -2.36E-07 |
| 12 | -2.3217 | 6.0573E-02 | -5.5597E-02 | 2.3558E-02 | -5.4959E-03 | 7.1486E-04 | -4.8666E-05 | 1.377E-06 |
| 13 | -2.5633 | 5.6966E-02 | -2.4332E-02 | 6.8101E-03 | -1.1454E-03 | 1.0993E-04 | -5.6134E-06 | 1.2567E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.67 | mm | 0.0107 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.45 | mm | 0.0516 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.24 | mm | 0.0739 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.68 | mm | 0.0774 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.3 | mm | 0.17 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.14 | mm | 0.113 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
