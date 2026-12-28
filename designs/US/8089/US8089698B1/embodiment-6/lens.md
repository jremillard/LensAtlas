# Wide-angle lens, 4 elements, 0.49 mm, f/2.6

- lens: US8089698B1/embodiment-6
- source: US8089698B1
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.49
- f_number: 2.6
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle optical lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 0.49 mm at f/2.6, with a half field
of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.09 | 2.15 | 1.543 / 56.5 | element 1, asphere |
| 2 | 0.55012 | 1.798 | air | asphere |
| 3 | 1.7732 | 2.557 | 1.634 / 23.8 | element 2, asphere |
| 4 | -31.8267 | 0.279 | air | asphere |
| 5 | infinity | 0.101 | air | stop |
| 6 | -563.2503 | 0.5 | 1.583 / 30.2 | element 3, asphere |
| 7 | 227.3873 | 0.05 | air | asphere |
| 8 | 1.49852 | 0.765 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.06874 | 0.273 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.272 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.96032 | -8.41174E-04 | 8.05109E-06 | 4.43143E-08 | -7.48853E-10 |
| 2 | -0.921045 | -1.09244E-01 | 1.59683E-02 | 2.92554E-03 | -1.3959E-04 |
| 3 | -0.0129992 | -1.56519E-02 | 4.97525E-03 | 9.53285E-04 | -3.3119E-04 |
| 4 | -401.709 | 1.22624E-01 | -1.46459E-01 | 2.06574E-01 | 0 |
| 6 | 0 | -7.31884E-02 | -4.84289E-01 | 3.15253E+00 | 0 |
| 7 | -19160.2 | -2.89925E-01 | -1.60077E-01 | 1.38228E-01 | 1.66493E-02 |
| 8 | 0 | -1.88957E-01 | 1.09666E-01 | 6.32483E-03 | -1.3813E-01 |
| 9 | 0 | 4.29897E-01 | 5.07014E-02 | -8.03101E-02 | 2.42884E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.49 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.07 | mm | 0.00856 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -277.6 | mm | 2.22 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
