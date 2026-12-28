# Wide-angle lens, 5 elements, 1.81 mm, f/2.2

- lens: US9013812B2/example-3
- source: US9013812B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.81
- f_number: 2.2
- half_field_deg: 73.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and 4
aspheric surfaces. The focal length is 1.81 mm at f/2.2, with a half field of 73.8 degrees.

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
- Half field: 73.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.435 | 0.55 | 1.8042 / 46.5 | element 1 |
| 2 | 1.898 | 1.236 | air |  |
| 3 | -3.007 | 0.516 | 1.5312 / 56 | element 2, asphere |
| 4 | 150 | 1 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.259 | 2.6 | 1.5312 / 56 | element 3, asphere |
| 7 | -2.466 | 0.32 | air | asphere |
| 8 | 4.347 | 2.211 | 1.7725 / 49.6 | element 4 |
| 9 | -2.201 | 0.55 | 1.9229 / 20.9 | element 5 |
| 10 | 18.103 | 0.15 | air |  |
| 11 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 12 | infinity | 1.644 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.234E-01 | -3.962E-02 | 9.652E-03 | -1.037E-03 | 0 | 0 | 0 |
| 4 | 0 | 1.506E-01 | -1.162E-03 | -5.841E-03 | 3.129E-03 | 6.55E-03 | 3.767E-03 | -1.68E-03 |
| 6 | 0 | 1.086E-02 | 1.191E-02 | -1.117E-02 | 2.39E-03 | 0 | 0 | 0 |
| 7 | 0 | 5.589E-03 | 1.365E-02 | -6.439E-03 | 1.599E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.54 | mm | 0.0283 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.54 | mm | 0.0443 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
