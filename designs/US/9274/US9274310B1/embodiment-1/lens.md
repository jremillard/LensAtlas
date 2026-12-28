# Miniature camera lens, 3 elements, 1.94 mm, f/2.4

- lens: US9274310B1/embodiment-1
- source: US9274310B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.94
- f_number: 2.4
- half_field_deg: 43.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens". It has 3
elements and 6 aspheric surfaces. The focal length is 1.94 mm at f/2.4, with a half field of 43.55
degrees.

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
- Half field: 43.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51 | 0.31 | 1.515 / 57 | element 1, stop, asphere |
| 2 | -8.91 | 0.37 | air | asphere |
| 3 | -1.47 | 0.85 | 1.515 / 57 | element 2, asphere |
| 4 | -0.61 | 0.13 | air | asphere |
| 5 | 0.95 | 0.26 | 1.642 / 22 | element 3, asphere |
| 6 | 0.45 | 0.3 | air | asphere |
| 7 | infinity | 0.21 | 1.517 / 64.2 |  |
| 8 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -20 | 5.7719E-01 | -2.7982E+00 | 7.8476E+00 | -1.5357E+01 | -1.3359E-01 | 6.696E-01 |
| 2 | -20 | -2.2185E-01 | -3.7423E-01 | 5.3999E-01 | -3.5228E+00 | 2.6834E+00 | 0 |
| 3 | -13.868 | -6.0285E-01 | -5.1521E-01 | 4.2973E+00 | -3.2765E+00 | -7.9978E-01 | 2.3561E-09 |
| 4 | -2.6352 | -5.1716E-01 | 1.2495E+00 | -2.777E+00 | 3.2382E+00 | -1.3536E-03 | -1.0881E+00 |
| 5 | -20 | -4.0463E-01 | 1.8777E-01 | 2.4741E-01 | -4.4163E-01 | 2.9039E-01 | -7.426E-02 |
| 6 | -4.4523 | -3.7943E-01 | 3.9587E-01 | -2.8206E-01 | 1.1301E-01 | -1.9795E-02 | 3.7188E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
