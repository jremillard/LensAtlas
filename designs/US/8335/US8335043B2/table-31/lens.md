# Miniature camera lens, 6 elements, 6.07 mm, f/2.81

- lens: US8335043B2/table-31
- source: US8335043B2
- example: Table 31, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: 2.81
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 6 elements and 10 aspheric surfaces. The focal length is 6.07 mm at f/2.81, with a half field of
39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.970101 | 1.154 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.650737 | 0.762 | air | asphere |
| 3 | 5.776628 | 0.705 | 1.65 / 21.4 | element 2, asphere |
| 4 | 4.853227 | 0.465 | air | asphere |
| 5 | -7.539413 | 0.83 | 1.633 / 23.4 | element 3, asphere |
| 6 | -9.463071 | 0.07 | air | asphere |
| 7 | infinity | 0.07 | air | stop |
| 8 | 3.549702 | 1.542 | 1.589 / 61.3 | element 4 |
| 9 | -1.836718 | 0.103 | air |  |
| 10 | -3.57173 | 0.655 | 1.583 / 30.2 | element 5, asphere |
| 11 | 4.832072 | 0.969 | air | asphere |
| 12 | 3.819151 | 0.676 | 1.633 / 23.4 | element 6, asphere |
| 13 | 2.843128 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.85087 | 4.4375E-02 | -1.19555E-02 | 1.38513E-03 | -5.63082E-05 |
| 2 | -2.29558 | 4.16058E-02 | -1.37225E-02 | 4.64149E-03 | -3.94447E-04 |
| 3 | -22.1336 | 3.341E-02 | -2.74508E-04 | -7.78169E-04 | -6.78565E-04 |
| 4 | -24.4387 | 5.97019E-02 | -8.02247E-04 | -6.25356E-03 | -9.86034E-04 |
| 5 | 28.825 | 3.94031E-02 | 6.52764E-04 | 3.19406E-03 | 6.31442E-04 |
| 6 | -68.4598 | 5.10779E-03 | 1.68297E-02 | -1.32994E-02 | 1.38554E-02 |
| 10 | 4.47433 | -7.5932E-02 | 8.15169E-03 | -3.66452E-03 | 8.27408E-04 |
| 11 | -65.305 | -2.66544E-02 | -4.3141E-03 | 3.56665E-04 | 2.01183E-05 |
| 12 | -89.2702 | -4.04839E-02 | 1.56362E-02 | -3.10768E-03 | 1.50119E-04 |
| 13 | -65.9334 | -7.87314E-02 | 2.03421E-02 | -2.71644E-03 | 1.94522E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.0243 | printed | TABLE-US-00031 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 87.72 | mm | 0.702 | printed | TABLE-US-00031 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -66.83 | mm | 0.535 | printed | TABLE-US-00031 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -70.37 | mm | 0.563 | printed | TABLE-US-00031 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00031 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.03 | mm | 0.192 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
