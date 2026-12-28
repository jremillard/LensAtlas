# Miniature camera lens, 4 elements, 3.5 mm, f/2.23

- lens: US9488801B1/embodiment-6
- source: US9488801B1
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.23
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.5 mm at
f/2.23, with a half field of 39.4 degrees.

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
- Half field: 39.4017 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56453 | 0.748 | 1.515 / 56.55 | element 1, stop, asphere |
| 2 | -90 | 0.044 | air | asphere |
| 3 | 10.628269 | 0.29 | 1.642 / 22.46 | element 2, asphere |
| 4 | 3.528062 | 0.492 | air | asphere |
| 5 | -2.991183 | 0.957 | 1.544 / 56.09 | element 3, asphere |
| 6 | -0.841921 | 0.03 | air | asphere |
| 7 | 75.151532 | 0.57 | 1.515 / 56.55 | element 4, asphere |
| 8 | 0.87958 | 0.279 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.13 |  |
| 10 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1471332 | -1.114494E-02 | -8.489585E-02 | 2.562717E-01 | -6.738303E-01 | 8.281685E-01 | -5.558668E-01 | 1.073077E-01 |
| 2 | -1063.089 | -2.185415E-01 | 9.114441E-02 | -2.487727E-01 | 3.80749E-01 | -1.103433E-01 | -2.045879E-01 | 8.919934E-02 |
| 3 | -881.7809 | -8.349209E-02 | 3.747543E-02 | -1.05117E+00 | 5.123206E+00 | -1.241264E+01 | 1.808955E+01 | -1.550777E+01 |
| 4 | 6.007459 | 2.629573E-02 | 5.451529E-02 | -3.551174E-01 | 1.231E+00 | -2.05875E+00 | 1.806683E+00 | -6.235037E-01 |
| 5 | 7.236101 | 1.126781E-02 | 1.573676E-01 | -1.189157E+00 | 3.606609E+00 | -6.438781E+00 | 7.496469E+00 | -5.466782E+00 |
| 6 | -6.081547 | -5.135853E-01 | 1.333901E+00 | -2.964713E+00 | 4.584002E+00 | -4.753545E+00 | 3.247978E+00 | -1.382603E+00 |
| 7 | -60.81157 | -1.476237E-01 | -2.26635E-02 | 9.400952E-02 | -5.020964E-02 | 1.251071E-02 | -1.553394E-03 | 7.609222E-05 |
| 8 | -5.793338 | -1.114576E-01 | 5.833245E-02 | -2.444296E-02 | 7.150626E-03 | -1.378744E-03 | 1.547448E-04 | -7.563403E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 7.077524E+00 | -1.318581E+00 |
| 4 | 0 | 0 |
| 5 | 2.221444E+00 | -3.811012E-01 |
| 6 | 3.287134E-01 | -3.317522E-02 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5002 | mm | 0.014 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.987 | mm | 0.0239 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.288 | mm | 0.0663 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.855 | mm | 0.0148 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.728 | mm | 0.0138 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4017 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- Surface 3 A20 is misprinted as -1.31858.1E+00 and read as -1.318581, which matches the patent's
  inflection-point table.
- **Doubtful value** `f_element2` (calculated -8.35957): printed -8.288 is at the 555 nm reference
  wavelength, the indices are d-line (-8.36 calculated).
