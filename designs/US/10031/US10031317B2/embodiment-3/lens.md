# Miniature camera lens, 3 elements, 4.1 mm, f/2.6

- lens: US10031317B2/embodiment-3
- source: US10031317B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.6
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 4.1 mm at
f/2.6, with a half field of 16.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.071 | 0.562 | 1.544 / 55.9 | element 1, asphere |
| 2 | -21.834 | 0.042 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | -49.982 | 0.734 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.45 | 0.877 | air | asphere |
| 6 | -1.296 | 0.43 | 1.614 / 25.6 | element 3, asphere |
| 7 | -1.533 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.738 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.953 | 4.6598E-02 | 2.9162E-01 | -8.8018E-01 | 1.44E+00 | -8.4453E-01 | 0 |
| 2 | -28.807 | -1.4902E-02 | 3.3203E-02 | 9.2165E-02 | -2.0531E-01 | 2.5333E-02 | 0 |
| 4 | 90 | -2.5988E-02 | 1.0968E-01 | -2.2558E-01 | 4.0544E-01 | -4.7403E-01 | 0 |
| 5 | -61.739 | 2.5578E+00 | -2.1221E+01 | 1.4656E+02 | -5.9063E+02 | 1.2666E+03 | -1.0836E+03 |
| 6 | 1.5098 | -2.0719E-01 | -5.5605E-01 | 3.2986E+00 | -1.0241E+01 | 1.3739E+01 | -3.3679E+00 |
| 7 | 0.34679 | -1.6727E-01 | -2.1222E-01 | 8.0169E-01 | -1.5422E+00 | 1.1937E+00 | -2.838E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.19 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -44.14 | mm | 0.353 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
