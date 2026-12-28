# Miniature camera lens, 5 elements, 2.57 mm, f/2.15

- lens: US9557535B1/embodiment-6
- source: US9557535B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.57
- f_number: 2.15
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.57 mm at f/2.15, with a half field of 42.3 degrees.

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
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.754 | 0.203 | 1.544 / 55.9 | element 1, asphere |
| 2 | -4.116 | 0.103 | air | asphere |
| 3 | infinity | -0.073 | air | stop |
| 4 | 2.487 | 0.316 | 1.544 / 55.9 | element 2, asphere |
| 5 | 5.247 | 0.324 | air | asphere |
| 6 | -15.838 | 0.293 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.241 | 0.092 | air | asphere |
| 8 | 15.811 | 0.981 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.743 | 0.217 | air | asphere |
| 10 | 33.228 | 0.4 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.772 | 0.5 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -74.18 | -1.6911E-01 | 3.3828E-01 | 1.9543E-01 | -1.4282E+00 | 2.1459E+00 | -1.147E+00 | 0 |
| 2 | 14.754 | 1.3703E-01 | 4.6707E-01 | -1.1356E+00 | 1.6763E+00 | -8.689E-01 | 6.7149E-02 | 0 |
| 4 | -18.938 | 3.4648E-01 | 1.2228E-01 | -1.5501E+00 | 3.054E+00 | -2.604E+00 | 0 | 0 |
| 5 | 2.7771 | -3.0105E-01 | 2.3386E-01 | -9.8035E-01 | 1.4422E+00 | -1.2042E+00 | 0 | 0 |
| 6 | -90 | -6.653E-01 | 5.5769E-01 | -1.9185E+00 | 2.9846E+00 | -9.7097E-01 | 0 | 0 |
| 7 | -90 | -1.9033E-01 | -1.6227E-01 | 7.1776E-01 | -7.6197E-01 | 3.7421E-01 | 0 | 0 |
| 8 | 22.084 | -9.656E-02 | 2.7021E-01 | -7.5795E-01 | 1.8986E+00 | -2.5723E+00 | 1.7213E+00 | -4.5567E-01 |
| 9 | -4.1069 | -3.9081E-01 | 6.3157E-01 | -8.2421E-01 | 7.5015E-01 | -3.2047E-01 | 4.9706E-02 | 0 |
| 10 | -34.004 | -2.0263E-01 | -1.1584E-01 | 3.5911E-01 | -3.3532E-01 | 1.6196E-01 | -3.9016E-02 | 3.6876E-03 |
| 11 | -4.6426 | -1.8063E-01 | 1.1675E-01 | -5.3678E-02 | 1.4444E-02 | -2.1685E-03 | 1.4289E-04 | 1.8193E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.57 | mm | 0.0103 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.35 | mm | 0.0668 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.12 | mm | 0.033 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.33 | mm | 0.0106 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
