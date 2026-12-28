# Miniature camera lens, 5 elements, 4.23 mm, f/2.03

- lens: US9001435B2/embodiment-6
- source: US9001435B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.03
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.23 mm at f/2.03, with a
half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.578 | 0.714 | 1.544 / 55.9 | element 1, asphere |
| 3 | 25.859 | 0.05 | air | asphere |
| 4 | -43.851 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.586 | 0.533 | air | asphere |
| 6 | 24.296 | 0.339 | 1.64 / 23.3 | element 3, asphere |
| 7 | 14.868 | 0.454 | air | asphere |
| 8 | -30.877 | 0.449 | 1.64 / 23.3 | element 4, asphere |
| 9 | 23.924 | 0.1 | air | asphere |
| 10 | 2.165 | 1.127 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.731 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.117 | -1.8408E-02 | 5.3217E-02 | -1.2442E-01 | 1.1219E-01 | -4.9541E-02 | -1.4144E-03 | 0 |
| 3 | -30 | -5.7183E-02 | -8.521E-02 | 3.491E-01 | -4.7765E-01 | 2.8085E-01 | -6.5095E-02 | 0 |
| 4 | -29.359 | -4.9402E-02 | 3.7745E-02 | 2.3339E-01 | -3.8817E-01 | 2.6166E-01 | -6.0713E-02 | 0 |
| 5 | -13.54 | 2.1372E-02 | 9.4486E-02 | -1.9447E-02 | 9.2701E-03 | -1.1484E-02 | 2.728E-02 | 0 |
| 6 | 4.992 | -1.0765E-01 | -1.0323E-01 | -2.405E-02 | 6.3307E-01 | -1.2621E+00 | 1.0169E+00 | -2.9476E-01 |
| 7 | -1 | -8.6199E-02 | -2.4123E-02 | -2.4356E-01 | 6.2038E-01 | -6.5292E-01 | 3.296E-01 | -6.2868E-02 |
| 8 | 4.3295 | 2.2922E-01 | -3.4272E-01 | 2.4649E-01 | -1.2988E-01 | 3.8279E-02 | -5.3444E-03 | 3.3966E-04 |
| 9 | -22.217 | 8.9359E-02 | -9.6407E-02 | 3.9029E-02 | -1.2125E-02 | 2.9539E-03 | -4.193E-04 | 2.3488E-05 |
| 10 | -2.4078 | -2.2282E-01 | 1.0533E-01 | -2.9458E-02 | 5.3236E-03 | -5.9933E-04 | 3.7911E-05 | -1.0277E-06 |
| 11 | -3.5742 | -1.041E-01 | 4.589E-02 | -1.5907E-02 | 3.587E-03 | -4.8178E-04 | 3.4471E-05 | -1.0043E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.73 | mm | 0.0618 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -60.74 | mm | 0.486 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21 | mm | 0.168 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -188.1 | mm | 1.5 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -186.581): nearly powerless 5th element (printed
  -188.1, calc -186.6), sensitive to rounded table values.
