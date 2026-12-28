# Miniature camera lens, 5 elements, 5.48 mm, f/2.85

- lens: US9581789B2/embodiment-5
- source: US9581789B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- f_number: 2.85
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.48 mm at f/2.85, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.421 | 0.79 | 1.544 / 55.9 | element 1, asphere |
| 2 | -23.256 | 0.062 | air | asphere |
| 3 | infinity | -0.01 | air | stop |
| 4 | -13.528 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 5 | 19.941 | 0.286 | air | asphere |
| 6 | -2.201 | 0.562 | 1.65 / 21.4 | element 3, asphere |
| 7 | -3.554 | 0.054 | air | asphere |
| 8 | -5.571 | 0.239 | 1.544 / 55.9 | element 4, asphere |
| 9 | -95.115 | 1.134 | air | asphere |
| 10 | -3.456 | 0.673 | 1.535 / 55.7 | element 5, asphere |
| 11 | 189.012 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.535 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.5843 | 2.5894E-01 | -2.4881E-01 | 2.4474E-01 | -1.9678E-01 | 9.1308E-02 | -2.7866E-02 |
| 2 | -90 | -1.0217E-01 | 1.2154E-01 | -3.7263E-02 | -8.1034E-02 | 5.2825E-02 | -8.4649E-03 |
| 4 | 22.64 | -2.0156E-02 | 1.7066E-01 | 6.1821E-01 | -2.5463E+00 | 3.5413E+00 | -1.7114E+00 |
| 5 | 63.815 | 1.4128E-01 | 1.9159E-03 | 1.1783E+00 | -5.2036E+00 | 9.4421E+00 | -5.8941E+00 |
| 6 | -17.588 | -1.473E-01 | 2.3453E-01 | -3.4711E-01 | 8.5103E-01 | -7.8289E-01 | 0 |
| 7 | -43.439 | -3.151E-01 | 1.4649E+00 | -3.6267E+00 | 4.891E+00 | -2.4494E+00 | 0 |
| 8 | -78.606 | -1.6153E-01 | 1.1573E+00 | -2.7179E+00 | 1.7319E+00 | 1.6939E+00 | -1.8073E+00 |
| 9 | 90 | 1.7489E-01 | 1.924E-01 | -9.4358E-01 | 1.1951E+00 | -6.7037E-01 | 1.4654E-01 |
| 10 | -55.88 | -1.9721E-01 | 1.7009E-01 | -5.5421E-02 | 1.367E-03 | -1.7526E-03 | 1.2019E-03 |
| 11 | -75.487 | -1.044E-01 | 2.3405E-02 | 1.4506E-02 | -9.8563E-03 | 1.8367E-03 | -1.1817E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.0219 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.77 | mm | 0.118 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.64 | mm | 0.0851 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.89 | mm | 0.0871 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.34 | mm | 0.0507 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
