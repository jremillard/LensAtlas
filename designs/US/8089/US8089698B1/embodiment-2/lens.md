# Wide-angle lens, 4 elements, 0.69 mm, f/2.4

- lens: US8089698B1/embodiment-2
- source: US8089698B1
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.69
- f_number: 2.4
- half_field_deg: 82
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle optical lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 0.69 mm at f/2.4, with a half field
of 82 degrees.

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
- Half field: 82.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7536 | 2.284 | 1.53 / 55.8 | element 1, asphere |
| 2 | 0.67603 | 1.553 | air | asphere |
| 3 | 1.81783 | 2.5 | 1.634 / 23.8 | element 2, asphere |
| 4 | 9.0386 | 0.218 | air | asphere |
| 5 | infinity | 0.111 | air | stop |
| 6 | 4.4105 | 0.951 | 1.514 / 56.8 | element 3, asphere |
| 7 | -1.56977 | 0.165 | air | asphere |
| 8 | -13.5704 | 1.118 | 1.514 / 56.8 | element 4, asphere |
| 9 | -0.98887 | 0.354 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.32473 | -8.67784E-04 | 8.69219E-06 | 4.97169E-08 | -1.41011E-09 |
| 2 | -0.915443 | -1.9097E-02 | -9.97416E-03 | 1.56406E-03 | -6.3519E-04 |
| 3 | -0.418775 | 9.08922E-03 | -3.61531E-03 | 1.21231E-03 | -1.4654E-04 |
| 4 | 5 | 8.74404E-02 | -1.47981E-02 | -1.92328E-02 | 8.8719E-02 |
| 6 | 4.14588 | -1.4276E-02 | 4.60424E-02 | -6.39053E-02 | 2.96453E-02 |
| 7 | -0.165566 | 1.42352E-01 | -3.04679E-01 | 1.86984E-01 | -2.97659E-02 |
| 8 | -1 | 5.70977E-02 | -1.47259E-01 | 4.00825E-02 | -1.55294E-02 |
| 9 | -0.648809 | 1.84832E-01 | 1.16912E-02 | -4.07328E-02 | 1.22181E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.69 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
