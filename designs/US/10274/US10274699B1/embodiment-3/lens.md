# Miniature camera lens, 6 elements, 3.964 mm, f/5.66

- lens: US10274699B1/embodiment-3
- source: US10274699B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.964
- f_number: 5.66
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.964 mm at f/5.66.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.674 | air | stop in the patent, stop |
| 2 | 2.713 | 0.489 | 1.4181 / 42.98 | 1 in the patent, element 1, asphere |
| 3 | 3.103 | 0.073 | air | 2 in the patent, asphere |
| 4 | 2.271 | 0.438 | 1.73956 / 70 | 3 in the patent, element 2, asphere |
| 5 | 4.259 | 0.355 | air | 4 in the patent, asphere |
| 6 | -67.379 | 0.372 | 1.66766 / 29.35 | 5 in the patent, element 3, asphere |
| 7 | -29.895 | 0.175 | air | 6 in the patent, asphere |
| 8 | -2.813 | 0.746 | 1.544301 / 70 | 7 in the patent, element 4, asphere |
| 9 | -1.67 | 0.112 | air | 8 in the patent, asphere |
| 10 | -4.582 | 0.417 | 1.58831 / 25 | 9 in the patent, element 5, asphere |
| 11 | -6.023 | 0.273 | air | 10 in the patent, asphere |
| 12 | 2.114 | 0.737 | 1.708438 / 28.13 | 11 in the patent, element 6, asphere |
| 13 | 1.354877 | 0.646 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.6199223 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 |
|---|---|---|---|
| 2 | 0 | 2.3688E-01 | -1.624565E-02 |
| 3 | 0 | -7.5512E+00 | -9.3713016E-02 |
| 4 | 0 | -4.7963E+00 | -8.647208E-03 |
| 5 | 0 | 1.3053E+01 | -4.7617121E-02 |
| 6 | 0 | 3.4288E+03 | -8.1438022E-02 |
| 7 | 0 | -7.0283E+02 | -2.8493153E-02 |
| 8 | 0 | 2.3304E+00 | 1.6041246E-02 |
| 9 | 0 | -2.4246E-01 | -2.329388E-03 |
| 10 | 0 | -2.1022E+01 | 7.7618494E-02 |
| 11 | 0 | -1.1387E+01 | -1.0125734E-01 |
| 12 | 0 | -2.4702E+01 | -1.0125734E-01 |
| 13 | 0 | -8.553E+00 | -1.3638453E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.964 | mm | 0.0159 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
