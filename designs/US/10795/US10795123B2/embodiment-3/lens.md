# Wide-angle lens, 6 elements, 1.11 mm, f/1.88

- lens: US10795123B2/embodiment-3
- source: US10795123B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 1.88
- half_field_deg: 74
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal
length is 1.11 mm at f/1.88, with a half field of 74 degrees.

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
- Half field: 74.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.677 | 1.25 | 1.806 / 40.7 | element 1 |
| 2 | 4.785 | 2.6 | air |  |
| 3 | -9.734 | 1.799 | 1.544 / 56 | element 2, asphere |
| 4 | 3.672 | 2.95 | air | asphere |
| 5 | -33.22 | 3.484 | 1.669 / 19.5 | element 3, asphere |
| 6 | -5.054 | 2.204 | air | asphere |
| 7 | infinity | 0.081 | air | stop |
| 8 | 3.647 | 3.085 | 1.544 / 56 | element 4, asphere |
| 9 | -1.146 | 0.03 | 1.485 / 53.2 | element 5, asphere |
| 10 | -1.166 | 0.639 | 1.669 / 19.5 | element 6, asphere |
| 11 | -2.665 | 1.025 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 |  |
| 13 | infinity | 1.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -99 | 1.1118E-02 | -8.1204E-04 | 4.0026E-05 | -1.3199E-06 | 1.7939E-08 |
| 4 | -1.0166 | 2.4142E-02 | -2.2362E-04 | -4.4367E-04 | 3.7059E-05 | -8.2585E-07 |
| 5 | 99 | -1.217E-03 | -1.6025E-05 | -1.7877E-07 | 1.6693E-06 | 0 |
| 6 | -1.9916 | 4.3732E-04 | 2.8503E-05 | 2.9292E-06 | 1.0212E-06 | 0 |
| 8 | -2.5858 | 1.4357E-02 | -3.2525E-03 | 3.1849E-03 | -9.89E-04 | 0 |
| 9 | -0.43412 | -2.5104E-01 | 3.3742E-01 | -7.909E-02 | -5.8084E-02 | 2.5476E-02 |
| 10 | -0.47674 | -1.4888E-01 | 1.425E-01 | -1.5477E-02 | -2.4926E-02 | 9.3746E-03 |
| 11 | -1.1811 | -3.8271E-03 | 9.3515E-03 | -1.5086E-03 | 1.7255E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.31 | mm | 0.0665 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.68 | mm | 0.0374 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.49 | mm | 0.0679 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.07 | mm | 0.0166 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.74 | mm | 0.0299 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
