# Wide-angle lens, 6 elements, 2.11 mm, f/2.03

- lens: US10175454B2/embodiment-4
- source: US10175454B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.03
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 2.11 mm at f/2.03, with a half field of 95 degrees.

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
- Half field: 95.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.021 | 2.815 | 1.729 / 54.7 | element 1 |
| 2 | 4.381 | 5.964 | air |  |
| 3 | -4.474 | 2.904 | 1.566 / 37.4 | element 2, asphere |
| 4 | -3.806 | 1.456 | air | asphere |
| 5 | 4.359 | 2.815 | 1.511 / 56.8 | element 3, asphere |
| 6 | -3.888 | -0.089 | air | asphere |
| 7 | infinity | 0.285 | air | stop |
| 8 | -34.563 | 0.43 | 1.661 / 20.3 | element 4, asphere |
| 9 | 2.786 | 0.085 | air | asphere |
| 10 | 3.925 | 1.386 | 1.511 / 56.8 | element 5, asphere |
| 11 | -2.668 | 1.154 | air | asphere |
| 12 | 26.621 | 0.491 | 1.614 / 26 | element 6, asphere |
| 13 | 2.664 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.4583 | -1.5388E-03 | 2.2886E-05 | -3.668E-06 | 2.4732E-07 | -4.1331E-09 | 0 | 0 |
| 4 | -5.0619 | -1.4551E-03 | -4.0641E-06 | 3.1475E-06 | -1.4714E-07 | 3.442E-09 | 0 | 0 |
| 5 | -0.79945 | 9.6207E-03 | -1.5569E-03 | 1.1199E-04 | 2.9978E-05 | -6.2244E-06 | 0 | 0 |
| 6 | -43.488 | -1.836E-02 | 1.8602E-02 | -1.8294E-02 | 8.6517E-03 | -1.5595E-03 | 0 | 0 |
| 8 | 9.8683 | 1.5303E-02 | -4.203E-02 | 1.8445E-02 | -4.3918E-03 | 0 | 0 | 0 |
| 9 | -1.8592 | -5.6959E-02 | 4.3501E-02 | -2.7523E-02 | 8.6529E-03 | -1.1886E-03 | 0 | 0 |
| 10 | 2.8872 | -5.8571E-02 | 4.9905E-02 | -2.3928E-02 | 5.1285E-03 | -1.3415E-04 | -8.0462E-05 | 0 |
| 11 | -3.2699 | -3.4425E-02 | 5.3039E-03 | 3.4213E-03 | -3.3502E-03 | 1.4499E-03 | -1.8268E-04 | 0 |
| 12 | 99 | -1.643E-01 | 5.2239E-02 | -1.383E-02 | 2.9545E-03 | -4.2198E-04 | 2.2556E-05 | 1.375E-06 |
| 13 | -11.065 | -9.2171E-02 | 3.4832E-02 | -1.09E-02 | 2.3816E-03 | -3.3525E-04 | 2.6773E-05 | -9.0855E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.64 | mm | 0.0611 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.52 | mm | 0.14 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.89 | mm | 0.0311 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
