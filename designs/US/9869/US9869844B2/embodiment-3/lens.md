# Wide-angle lens, 5 elements, 2.955 mm, f/1.8

- lens: US9869844B2/embodiment-3
- source: US9869844B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.955
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.955 mm at
f/1.8, with a half field of 50 degrees.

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
- Half field: 50.0004 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.203935 | air | stop |
| 2 | 1.91018 | 0.30986 | 1.565 / 54.5 | element 1, asphere |
| 3 | 4.36749 | 0.297787 | air | asphere |
| 4 | -9.7561 | 0.426002 | 1.565 / 58 | element 2, asphere |
| 5 | -11.9708 | 0.051096 | air | asphere |
| 6 | 5.88369 | 0.432453 | 1.65 / 21.4 | element 3, asphere |
| 7 | -29.0947 | 0.197573 | air | asphere |
| 8 | -2.13348 | 1.413447 | 1.565 / 58 | element 4, asphere |
| 9 | -0.76147 | 0.05 | air | asphere |
| 10 | 6.74245 | 0.661254 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.84227 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.280045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.195575 | 2.1098E-02 | 1.87134E-02 | 1.22986E-05 | 6.62226E-03 | 3.50952E-03 | 2.93906E-08 |
| 3 | -11.082252 | 3.84959E-02 | -1.25369E-02 | 2.65725E-02 | -4.53835E-02 | 2.9778E-02 | -2.11407E-08 |
| 4 | -48.127628 | -6.48227E-02 | -4.71971E-02 | 3.47244E-02 | -1.14042E-01 | -8.28942E-03 | 5.82026E-09 |
| 5 | 50 | -4.28616E-01 | 2.91525E-01 | -2.09946E-01 | 9.03901E-02 | -6.6003E-02 | 1.8077E-03 |
| 6 | -50 | -3.64092E-01 | 1.18029E-01 | -1.41892E-01 | -7.43997E-03 | 1.32816E-01 | -1.2271E-01 |
| 7 | 50 | -1.8808E-03 | -5.46341E-02 | 3.48135E-02 | -3.17837E-02 | 1.18334E-02 | -3.72313E-04 |
| 8 | 0.538566 | 2.7634E-02 | 1.28731E-01 | -9.60141E-02 | -1.7214E-02 | 3.53436E-02 | -8.1659E-03 |
| 9 | -3.220211 | -9.65255E-02 | 2.53395E-02 | -3.80742E-03 | -1.87618E-03 | 3.11461E-04 | 1.16729E-04 |
| 10 | 10.666839 | -9.31223E-03 | -6.58766E-02 | 4.6094E-02 | -2.08689E-02 | 5.08219E-03 | -5.26831E-04 |
| 11 | -5.52109 | -2.26589E-02 | 9.41866E-04 | 1.38497E-04 | -3.2221E-05 | -1.88603E-07 | 1.52246E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95522 | mm | 0.0118 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.72759 | mm | 0.0458 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.50343 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52196 | mm | 0.0122 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.53667 | mm | 0.0123 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 7.56608), `f_element5` (calculated -1.54918):
  patent's element focal length is at the 555 nm reference; the printed index 1.65 is the d-line
  value (~0.8% off).
