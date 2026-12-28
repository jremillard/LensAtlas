# Wide-angle lens, 6 elements, 1.16 mm, f/2.05

- lens: US8441746B2/embodiment-1
- source: US8441746B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: 2.05
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide angle photographic lens
assembly". It has 6 elements and 10 aspheric surfaces. The focal length is 1.16 mm at f/2.05, with a
half field of 90.1 degrees.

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
- Half field: 90.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.051 | 1.04 | 1.804 / 46.6 | element 1 |
| 2 | 2.732 | 2.143 | air |  |
| 3 | -4.2594 | 3.877 | 1.634 / 23.8 | element 2, asphere |
| 4 | -2.11531 | 0.1 | air | asphere |
| 5 | infinity | 0.172 | air | stop |
| 6 | -1.67296 | 1.097 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.91527 | 0.1 | air | asphere |
| 8 | 3.9528 | 1.127 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.30447 | 0.1 | air | asphere |
| 10 | -0.9562 | 0.482 | 1.634 / 23.8 | element 5, asphere |
| 11 | 6.2069 | 0.1 | air | asphere |
| 12 | 5.247 | 1.562 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.39733 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.1 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.4 | 1.516 / 64.1 |  |
| 17 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -18.3603 | -1.10912E-02 | 1.73853E-03 | -1.02019E-04 | 8.72225E-07 | -1.01587E-25 |
| 4 | -12.6244 | -5.0151E-02 | 6.71058E-02 | -4.4442E-02 | 1.14289E-02 | -1.01617E-25 |
| 6 | -0.451463 | 1.61062E-01 | -2.69888E-01 | 3.14872E-01 | -2.07206E-01 | -1.01617E-25 |
| 7 | 0.726299 | -6.93195E-02 | 3.7645E-02 | -4.51197E-03 | 7.87134E-03 | -1.01617E-25 |
| 8 | -18.9351 | -7.59803E-02 | -1.08313E-03 | -1.26653E-03 | 1.44193E-03 | -1.01617E-25 |
| 9 | -3.56827 | -5.01832E-02 | -1.96329E-02 | 6.74736E-03 | -1.67452E-03 | -1.01617E-25 |
| 10 | -1.86678 | 3.53435E-02 | -1.94252E-03 | -7.84421E-03 | 2.072E-03 | -1.01618E-25 |
| 11 | 4.08173 | 1.98777E-02 | 2.53019E-04 | -1.56275E-03 | -1.24234E-04 | 0 |
| 12 | -1.04401 | 7.39656E-03 | -1.71646E-03 | 1.47697E-03 | -3.42319E-04 | 0 |
| 13 | -1.8416 | 1.09471E-02 | 3.19449E-03 | -1.81703E-03 | 5.29497E-04 | -1.0162E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.98 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 40.82 | mm | 0.327 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.27 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
