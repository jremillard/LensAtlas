# Wide-angle lens, 5 elements, 1.81 mm, f/2.2

- lens: US9013812B2/example-4
- source: US9013812B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.81
- f_number: 2.2
- half_field_deg: 74.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and 4
aspheric surfaces. The focal length is 1.81 mm at f/2.2, with a half field of 74.9 degrees.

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
- Half field: 74.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.109 | 0.906 | 1.8042 / 46.5 | element 1 |
| 2 | 2 | 1.351 | air |  |
| 3 | -3.422 | 0.513 | 1.497 / 81.6 | element 2, asphere |
| 4 | 150 | 1.021 | air | asphere |
| 5 | infinity | 0.02 | air | stop |
| 6 | 3.505 | 2.574 | 1.497 / 81.6 | element 3, asphere |
| 7 | -2.342 | 0.32 | air | asphere |
| 8 | 4.709 | 2.211 | 1.8061 / 40.7 | element 4 |
| 9 | -2.204 | 0.55 | 1.9229 / 20.9 | element 5 |
| 10 | 17.911 | 0.3 | air |  |
| 11 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 12 | infinity | 1.677 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.08758 | 1.226E-01 | -3.857E-02 | 9.747E-03 | -1.055E-03 | 0 | 0 | 0 |
| 4 | 0 | 1.552E-01 | -4.032E-03 | -7.084E-03 | 3.828E-03 | 7.414E-03 | 3.805E-03 | -2.501E-03 |
| 6 | 0 | 1.009E-02 | 1.286E-02 | -1.063E-02 | 2.381E-03 | 0 | 0 | 0 |
| 7 | 0 | 4.848E-03 | 1.354E-02 | -6.414E-03 | 1.593E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.72 | mm | 0.0538 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
