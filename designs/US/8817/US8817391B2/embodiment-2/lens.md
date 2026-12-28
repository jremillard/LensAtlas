# Miniature camera lens, 4 elements, 2.99 mm, f/2.83

- lens: US8817391B2/embodiment-2
- source: US8817391B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.83
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.99 mm at f/2.83, with a half field of 37.2
degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.58 | 0.363 | 1.542 / 62.9 | element 1, asphere |
| 3 | -10.633 | 0.149 | air | asphere |
| 4 | 81.367 | 0.378 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.27 | 0.256 | air | asphere |
| 6 | -98.269 | 0.987 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.733 | 0.12 | air | asphere |
| 8 | -8.685 | 0.302 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.878 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.545 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15269 | -2.3609E-02 | -7.0145E-03 | -1.4697E-01 | -1.2503E-01 | 5.5467E-01 | 4.5721E-01 | -3.2283E+00 |
| 3 | -91.715 | -2.9219E-02 | -2.0351E-02 | -2.9285E-01 | 7.3092E-01 | -5.8722E-01 | -3.1971E-01 | -1.3362E+00 |
| 4 | 100 | -2.5673E-02 | -3.6805E-02 | 4.2682E-02 | 5.261E-02 | 2.5147E-01 | -9.7121E-02 | -6.5668E-01 |
| 5 | 1.6168 | 1.2425E-02 | -1.0576E-03 | -2.3236E-02 | 9.1609E-02 | 2.3286E-03 | -5.3219E-03 | -5.7544E-02 |
| 6 | 100 | 2.2666E-03 | 2.8053E-02 | 5.6619E-02 | -1.5619E-01 | 2.6075E-01 | -1.5138E-01 | 2.1106E-02 |
| 7 | -4.0425 | -1.8715E-01 | 1.3494E-01 | -9.0644E-02 | 5.2528E-02 | 2.1392E-02 | -1.1737E-02 | 2.125E-03 |
| 8 | -1 | -1.9039E-01 | -3.1179E-02 | 1.1534E-01 | -9.6877E-02 | 4.6806E-02 | -1.0081E-02 | 6.2336E-04 |
| 9 | -7.8647 | -1.7014E-01 | 9.5296E-02 | -4.5747E-02 | 1.4445E-02 | -3.4806E-03 | 6.944E-04 | -8.4449E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.47 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- The spaces are those for an object at infinity; for an object at 100 mm the patent gives surface 3
  thickness 0.211 mm and f = 2.97 mm.
