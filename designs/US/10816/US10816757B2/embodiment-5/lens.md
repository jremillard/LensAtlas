# Camera lens, 5 elements, 5.61 mm, f/1.8

- lens: US10816757B2/embodiment-5
- source: US10816757B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.61
- f_number: 1.8
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 4 aspheric surfaces. The focal length is 5.61 mm at f/1.8,
with a half field of 29 degrees.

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
- Half field: 28.9964 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.335776598 | 0.6 | 1.76181 / 26.5988 | element 1, asphere |
| 2 | 2.617784073 | 1.549 | air | asphere |
| 3 | 14.61886373 | 3.294 | 1.788 / 47.4726 | element 2 |
| 4 | -4.223985534 | 0.2 | air |  |
| 5 | infinity | 2.178 | air | stop |
| 6 | -2.110777373 | 1.755 | 1.5112 / 56.8 | element 3, asphere |
| 7 | -2.407652844 | 0.2 | air | asphere |
| 8 | 9.176181541 | 2.659 | 1.66672 / 48.4005 | element 4 |
| 9 | -14.14978658 | 0.001 | air |  |
| 10 | -14.14978658 | 0.6 | 1.92285 / 18.8915 | element 5 |
| 11 | 12.52591863 | 0.472 | air |  |
| 12 | infinity | 0.61 | 1.517 / 64.13 |  |
| 13 | infinity | 0.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.871778E-04 | -9.709369E-04 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 4.097656E-03 | -1.744393E-03 | 0 | 0 | 0 | 0 | 0 |
| 6 | -1.09379 | 1.895111E-02 | -5.777729E-02 | 6.927662E-02 | -4.271809E-02 | 1.414412E-02 | -2.376358E-03 | 1.587262E-04 |
| 7 | -0.2098885 | 1.083314E-02 | -3.03082E-03 | 2.536185E-03 | -9.221773E-04 | 1.88715E-04 | -1.935029E-05 | 8.082645E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6104 | mm | 0.0224 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.153 | mm | 0.0812 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.48952 | mm | 0.0359 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.2595 | mm | 0.266 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.71593 | mm | 0.0697 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.05563 | mm | 0.0564 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -7.12278): printed at 555 nm, indices are d-line
  values.
