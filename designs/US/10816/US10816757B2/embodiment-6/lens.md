# Camera lens, 5 elements, 4.879 mm, f/1.8

- lens: US10816757B2/embodiment-6
- source: US10816757B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.879
- f_number: 1.8
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 2 aspheric surfaces. The focal length is 4.879 mm at f/1.8,
with a half field of 32.3 degrees.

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
- Half field: 32.2983 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5 | 0.6 | 1.7847 / 25.7197 | element 1 |
| 2 | 3.899803314 | 3.253 | air |  |
| 3 | 5.721586842 | 2.026 | 1.816 / 46.5692 | element 2 |
| 4 | -37.04148058 | 0.367 | air |  |
| 5 | infinity | 2.394 | air | stop |
| 6 | -3.477619789 | 1.15 | 1.5112 / 56.8 | element 3, asphere |
| 7 | -2.822943449 | 0.05 | air | asphere |
| 8 | 6.311267775 | 3.841 | 1.7 / 48.1099 | element 4 |
| 9 | -3.787878788 | 0.001 | air |  |
| 10 | -3.787878788 | 0.797 | 1.9229 / 18.8955 | element 5 |
| 11 | 12.5 | 0.27 | air |  |
| 12 | infinity | 0.61 | 1.517 / 64.13 |  |
| 13 | infinity | 1.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0.9960701 | -2.499999E-03 | -2.153521E-03 | 2.598767E-03 | -1.748486E-03 | 6.299144E-04 | -1.119857E-04 | 7.875472E-06 |
| 7 | 0.2820162 | 9.472432E-03 | -8.990167E-03 | 6.555059E-03 | -2.598665E-03 | 5.975265E-04 | -7.285253E-05 | 3.753844E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.879 | mm | 0.0195 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.40091 | mm | 0.0592 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.18185 | mm | 0.0495 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.3258 | mm | 0.147 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.99619 | mm | 0.032 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.04848 | mm | 0.0244 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -3.07755): printed at 555 nm, indices are d-line
  values.
