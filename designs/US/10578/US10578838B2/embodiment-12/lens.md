# Miniature camera lens, 5 elements, 5.11 mm, f/2.69

- lens: US10578838B2/embodiment-12
- source: US10578838B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 2.69
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.11 mm at f/2.69, with a half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.412 | air | stop |
| 2 | 1.321 | 0.562 | 1.545 / 56.1 | element 1, asphere |
| 3 | 11.899 | 0.085 | air | asphere |
| 4 | -14.128 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.135 | 0.209 | air | asphere |
| 6 | infinity | 0.142 | air |  |
| 7 | 3.888 | 0.407 | 1.66 / 20.4 | element 3, asphere |
| 8 | 13.231 | 0.373 | air | asphere |
| 9 | -5.362 | 0.3 | 1.614 / 26 | element 4, asphere |
| 10 | -7.494 | 1.221 | air | asphere |
| 11 | -2.872 | 0.446 | 1.544 / 56 | element 5, asphere |
| 12 | 24.936 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21687 | 7.4088E-03 | 4.2689E-02 | -4.5218E-02 | 1.7279E-02 | 2.6921E-02 | 0 | 0 |
| 3 | 68.382 | 4.7559E-03 | 2.8093E-01 | -1.0123E+00 | 1.6317E+00 | -9.1118E-01 | 0 | 0 |
| 4 | 90 | 7.8797E-02 | 2.4937E-01 | -1.1712E+00 | 2.382E+00 | -2.0148E+00 | 4.8872E-01 | 0 |
| 5 | -3.2484 | 7.9183E-02 | 3.1472E-01 | -1.4489E+00 | 3.9411E+00 | -4.7575E+00 | 2.1749E+00 | 0 |
| 7 | -8.3955 | -6.0537E-02 | -9.4476E-02 | 4.9438E-01 | -1.0517E+00 | 1.285E+00 | -5.3574E-01 | 0 |
| 8 | 51.294 | -1.5193E-01 | 9.0377E-02 | -6.7059E-01 | 1.6594E+00 | -1.8805E+00 | 9.1213E-01 | 0 |
| 9 | 21.818 | -1.7798E-01 | 1.7024E-01 | -7.9085E-01 | 6.5856E-01 | 5.8297E-01 | -1.1405E+00 | 4.6947E-01 |
| 10 | 17.116 | -5.3732E-02 | 1.7076E-01 | -5.5806E-01 | 8.7736E-01 | -6.5906E-01 | 2.3869E-01 | -3.393E-02 |
| 11 | -25.623 | -2.5014E-01 | 2.4915E-01 | -1.808E-01 | 8.2231E-02 | -2.1203E-02 | 2.8581E-03 | -1.5762E-04 |
| 12 | -99 | -1.4117E-01 | 9.7232E-02 | -5.1349E-02 | 1.6825E-02 | -3.3623E-03 | 3.7994E-04 | -1.8571E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.2 | mm | 0.0656 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.46 | mm | 0.26 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
