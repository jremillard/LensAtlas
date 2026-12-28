# Miniature camera lens, 5 elements, 3.49 mm, f/2.04

- lens: US10539804B2/embodiment-4
- source: US10539804B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.49
- f_number: 2.04
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, camera
module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.49
mm at f/2.04, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.423 | 0.587 | 1.545 / 56.1 | element 1, asphere |
| 3 | 8.744 | 0.049 | air | asphere |
| 4 | 8.512 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.004 | 0.169 | air | asphere |
| 6 | infinity | 0.162 | air |  |
| 7 | -73.466 | 0.523 | 1.544 / 56 | element 3, asphere |
| 8 | -100 | 0.357 | air | asphere |
| 9 | 87.853 | 0.563 | 1.544 / 56 | element 4, asphere |
| 10 | -1.108 | 0.267 | air | asphere |
| 11 | -3.067 | 0.34 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.302 | 0.5 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18377 | -1.5373E-02 | 1.362E-01 | -4.3499E-01 | 6.2211E-01 | -3.8754E-01 | 0 | 0 |
| 3 | 20.125 | -3.0395E-01 | 6.8203E-01 | -7.8626E-01 | 1.7994E-01 | 6.4466E-02 | 0 | 0 |
| 4 | -3.7459 | -3.7053E-01 | 1.1288E+00 | -1.4182E+00 | 7.0141E-01 | -4.901E-02 | 0 | 0 |
| 5 | 2.3442 | -1.6078E-01 | 6.6418E-01 | -9.0459E-01 | 7.3394E-01 | -1.8177E-01 | 0 | 0 |
| 7 | 0 | -2.4321E-01 | 3.2677E-02 | 8.495E-02 | -4.8979E-01 | 4.3708E-01 | 0 | 0 |
| 8 | 0 | -1.8813E-01 | -1.5778E-02 | -6.7829E-02 | 1.6563E-01 | -1.8519E-01 | 8.8241E-02 | 0 |
| 9 | 0 | 1.9114E-02 | -9.2318E-02 | 6.7191E-02 | -5.6716E-02 | 2.8827E-02 | -5.3565E-03 | 3.8861E-04 |
| 10 | -0.80532 | 3.6682E-01 | -3.8632E-01 | 3.3185E-01 | -1.6217E-01 | 4.4494E-02 | -6.4742E-03 | 1.048E-04 |
| 11 | -19.766 | -1.0033E-01 | -1.3491E-01 | 1.8696E-01 | -8.5802E-02 | 1.9561E-02 | -2.2529E-03 | 0 |
| 12 | -7.6132 | -1.2934E-01 | 6.7047E-02 | -2.7074E-02 | 7.623E-03 | -1.4189E-03 | 1.5179E-04 | -6.8293E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -512.48 | mm | 4.1 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.67 | mm | 0.0134 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
