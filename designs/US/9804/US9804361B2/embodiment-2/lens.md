# Wide-angle lens, 4 elements, 1.476 mm, f/1.8

- lens: US9804361B2/embodiment-2
- source: US9804361B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.476
- f_number: 1.8
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.476 mm at f/1.8,
with a half field of 55 degrees.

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
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.17320171 | 0.543 | 1.544 / 56.09 | element 1, asphere |
| 2 | 2.004857898 | 2.004 | air | asphere |
| 3 | 2.511953655 | 1.97 | 1.642 / 22.46 | element 2, asphere |
| 4 | 4.261245264 | 0.36 | air | asphere |
| 5 | infinity | 0.214 | air | stop |
| 6 | 4.483300468 | 1.6 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.802964898 | 0.267 | air | asphere |
| 8 | -0.565824898 | 0.687 | 1.642 / 22.46 | element 4, asphere |
| 9 | -0.851119115 | 0.025 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.13 |  |
| 11 | infinity | 1.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 90 | 1.989971E-03 | 2.221009E-05 | -3.516177E-06 | 9.10112E-08 |
| 2 | -0.6 | -2.638123E-02 | 2.741218E-03 | -1.731701E-04 | -2.720129E-06 |
| 3 | 0.1443372 | -1.404343E-02 | 2.517781E-03 | -5.397262E-04 | 3.267399E-05 |
| 4 | -39.04987 | 7.950973E-02 | 1.919216E-02 | -3.798488E-02 | 2.555043E-02 |
| 6 | -64.77464 | 5.664874E-02 | -3.199162E-02 | 1.253943E-02 | -1.402971E-03 |
| 7 | -2.683998 | -9.928432E-03 | 4.555401E-02 | -7.260194E-02 | 2.036139E-02 |
| 8 | -2.077862 | 9.165974E-02 | -2.324906E-02 | -2.539786E-02 | 6.510477E-03 |
| 9 | -1.779174 | 2.571165E-02 | 2.763049E-03 | 6.910701E-04 | -2.631213E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4756 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.563 | mm | 0.0285 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.549 | mm | 0.0524 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.397 | mm | 0.0112 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -48.584 | mm | 0.389 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 6.61748): the printed focal length is computed at the
  555 nm reference wavelength, the table's indices are d-line values (shifting n to 555 nm
  reproduces it).
- **Doubtful value** `f_element4` (calculated -44.9546): the printed focal length is computed at the
  555 nm reference wavelength, the table's indices are d-line values (shifting n to 555 nm
  reproduces it). The meniscus is very sensitive to the index.
