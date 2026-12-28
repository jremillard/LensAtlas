# Camera lens, 5 elements, 10.9 mm, f/2.83

- lens: US10802251B2/embodiment-5
- source: US10802251B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.9
- f_number: 2.83
- half_field_deg: 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.9 mm at f/2.83, with a half field of 14.8 degrees.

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
- Half field: 14.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.599 | air | stop |
| 2 | 3.388 | 1.852 | 1.545 / 56 | element 1, asphere |
| 3 | -7.01 | 0.322 | air | asphere |
| 4 | -2.729 | 2.161 | 1.584 / 28.2 | element 2, asphere |
| 5 | -19.84 | 0.05 | air | asphere |
| 6 | 5.268 | 1.22 | 1.66 / 20.4 | element 3, asphere |
| 7 | 16.773 | -0.132 | air | asphere |
| 8 | infinity | 0.283 | air |  |
| 9 | -154.059 | 0.191 | 1.66 / 20.4 | element 4, asphere |
| 10 | 11.224 | 0.438 | air | asphere |
| 11 | -112.565 | 0.387 | 1.639 / 23.3 | element 5, asphere |
| 12 | 12.747 | 1.5 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.2992 | -3.3168E-03 | -1.0078E-03 | 1.0915E-03 | -7.9231E-04 | 2.1708E-04 | -2.4453E-05 | 0 |
| 3 | -8.1362 | 2.5958E-02 | -8.4262E-03 | 3.4622E-03 | -2.072E-03 | 3.5626E-04 | -8.1109E-06 | 0 |
| 4 | -1.3838 | 5.4306E-02 | -2.4645E-02 | 8.3363E-03 | -2.9022E-03 | 4.5991E-04 | -9.5991E-06 | 0 |
| 5 | 42.495 | 5.3319E-02 | -5.1477E-02 | 1.9297E-02 | -1.1781E-03 | -7.5071E-04 | 1.7726E-04 | 0 |
| 6 | 0.26056 | 1.1826E-02 | -2.7967E-02 | 7.8142E-03 | 2.5552E-03 | -1.3236E-03 | 1.7898E-04 | 0 |
| 7 | -35.523 | -8.8314E-02 | 4.5923E-02 | -1.6601E-02 | 1.6542E-03 | -3.981E-04 | 2.658E-04 | 0 |
| 9 | -1 | -1.1828E-01 | 6.9237E-02 | -9.0305E-03 | 1.2023E-02 | -2.9045E-02 | 1.5289E-02 | -2.4173E-03 |
| 10 | -29.068 | -6.4849E-02 | 5.4471E-02 | -2.1634E-02 | 3.5373E-02 | -3.9457E-02 | 1.6673E-02 | -2.3891E-03 |
| 11 | -1 | -9.3869E-02 | 3.2145E-02 | -7.0581E-02 | 1.1737E-01 | -8.7094E-02 | 2.922E-02 | -3.6438E-03 |
| 12 | 48.833 | -7.4399E-02 | 1.8281E-02 | -1.0411E-02 | 1.4314E-02 | -1.0406E-02 | 3.2588E-03 | -3.6817E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.17 | mm | 0.0894 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.85 | mm | 0.127 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.91 | mm | 0.143 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
