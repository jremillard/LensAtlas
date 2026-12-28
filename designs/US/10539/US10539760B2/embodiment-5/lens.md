# Wide-angle lens, 6 elements, 3.22 mm, f/1.86

- lens: US10539760B2/embodiment-5
- source: US10539760B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 1.86
- half_field_deg: 59.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length
is 3.22 mm at f/1.86, with a half field of 59.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.494 | 0.7 | 1.517 / 64.2 | element 1 |
| 2 | 2.388 | 1.987 | air |  |
| 3 | -8.12 | 0.895 | 1.544 / 56 | element 2, asphere |
| 4 | 7.73 | 0.07 | air | asphere |
| 5 | 7.39 | 2.28 | 1.804 / 46.6 | element 3 |
| 6 | -6.841 | -0.082 | air |  |
| 7 | infinity | 0.546 | air | stop |
| 8 | 2.697 | 2.005 | 1.544 / 56 | element 4, asphere |
| 9 | -3.222 | -0.42 | air | asphere |
| 10 | infinity | 0.47 | air |  |
| 11 | -2.765 | 0.683 | 1.639 / 23.5 | element 5, asphere |
| 12 | 15.678 | 1.451 | air | asphere |
| 13 | 5.135 | 1.406 | 1.534 / 55.9 | element 6, asphere |
| 14 | 13.901 | 0.3 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.971 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.8777E-02 | 6.7547E-03 | -1.5423E-03 | 3.0923E-04 | -2.8302E-05 |
| 4 | -0.89949 | -2.8248E-02 | 7.8365E-03 | -1.7157E-03 | 3.2556E-04 | -2.9194E-05 |
| 8 | 0.038565 | -8.5587E-03 | 1.1127E-03 | -8.0457E-04 | 1.8783E-04 | -2.0668E-05 |
| 9 | -0.14721 | -1.8534E-03 | 1.2687E-02 | -6.0044E-03 | 1.3505E-03 | -1.1908E-04 |
| 11 | 0.011601 | 3.694E-02 | -1.6604E-03 | -2.1578E-03 | 7.5578E-04 | -7.6495E-05 |
| 12 | 15.296 | 4.6345E-02 | -1.1455E-02 | 3.4656E-03 | -7.2626E-04 | 6.717E-05 |
| 13 | -0.062113 | -3.0552E-03 | -2.6439E-04 | 1.1588E-04 | -1.4812E-05 | 5.7635E-07 |
| 14 | 0 | -5.9118E-03 | -2.5844E-04 | 7.7155E-05 | -7.524E-06 | 1.7297E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.04 | mm | 0.0403 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.14 | mm | 0.0571 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.76 | mm | 0.0381 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.45 | mm | 0.116 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
