# Miniature camera lens, 5 elements, 2 mm, f/1.95

- lens: US9036274B2/embodiment-2
- source: US9036274B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 1.95
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2 mm at f/1.95, with a half
field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.946 | 0.319 | 1.544 / 55.9 | element 1, asphere |
| 2 | 6.644 | 0.011 | air | asphere |
| 3 | infinity | 0.138 | air | stop |
| 4 | 1.3 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.152 | 0.177 | air | asphere |
| 6 | -36.557 | 0.697 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.638 | 0.081 | air | asphere |
| 8 | -0.433 | 0.24 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.667 | 0.152 | air | asphere |
| 10 | 0.71 | 0.314 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.52 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.7405 | -6.578E-02 | 2.8078E-01 | -1.8591E+00 | 4.2533E+00 | -6.0522E+00 | 8.1114E-02 | 0 |
| 2 | -15.937 | -6.7099E-01 | 1.2E+00 | -1.6537E+00 | -3.2367E+00 | 6.5976E+00 | -1.452E-01 | 0 |
| 4 | -10.439 | -6.8261E-01 | -5.5212E-01 | 1.638E+00 | -3.9696E+00 | 1.085E+00 | 1.5401E-01 | 0 |
| 5 | -2.8899 | -7.5765E-01 | -8.4276E-02 | 7.769E-01 | -3.3446E-02 | -2.3421E+00 | 9.7944E-01 | 0 |
| 6 | -20 | -1.8278E-01 | -2.4017E-01 | -1.0705E+00 | 2.8154E+00 | 2.7789E+00 | -7.9853E+00 | -1.9312E+00 |
| 7 | -0.72256 | 2.0621E-01 | 5.9999E-02 | -3.6809E-01 | -4.9927E-02 | 1.7225E+00 | -1.5303E+00 | 0 |
| 8 | -2.1607 | -1.3167E-01 | -7.1336E-02 | 1.0755E+00 | -1.8725E+00 | 1.056E+00 | 1.8386E+00 | -1.8122E+00 |
| 9 | -0.89597 | 6.2449E-01 | -5.8496E-01 | 3.1512E-01 | 2.264E-01 | -1.5103E-01 | -3.5801E-02 | 1.1147E-01 |
| 10 | -4.7903 | -2.4986E-01 | 1.3591E-02 | 1.4815E-02 | 3.7187E-02 | -1.9278E-02 | -3.1811E-03 | 3.0885E-03 |
| 11 | -3.1116 | -2.113E-01 | 8.7908E-02 | -3.1716E-02 | 9.0786E-03 | -5.7992E-03 | 2.0718E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -37.37 | mm | 0.299 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.17 | mm | 0.0254 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.57 | mm | 0.0686 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
