# Wide-angle lens, 5 elements, 2.4 mm, f/2.2

- lens: US9223114B2/embodiment-5
- source: US9223114B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.2
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.4 mm at f/2.2, with a half field of 48.5 degrees.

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
- Half field: 48.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.593 | 0.34 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.27 | 0.134 | air | asphere |
| 3 | infinity | 0.177 | air | stop |
| 4 | -32.164 | 0.331 | 1.544 / 55.9 | element 2, asphere |
| 5 | -17.339 | 0.05 | air | asphere |
| 6 | 1.908 | 0.236 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.12 | 0.204 | air | asphere |
| 8 | -2.732 | 0.826 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.972 | 0.03 | air | asphere |
| 10 | 1.514 | 0.563 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.782 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.8518 | -1.1491E-02 | 6.9009E-01 | -3.4472E+00 | 8.6285E+00 | -1.1351E+01 | 5.5859E+00 | 0 |
| 2 | 1.6657 | -3.4212E-02 | 1.9009E-02 | -1.0099E+00 | 2.2205E+00 | -4.8591E+00 | 4.9804E+00 | 0 |
| 4 | -70 | 2.2715E-03 | -7.674E-01 | 1.0166E+00 | -1.609E+00 | 2.9565E+00 | -8.8194E+00 | 0 |
| 5 | -1 | -1.7789E-01 | -9.2186E-01 | 5.8108E+00 | -1.9353E+01 | 3.4647E+01 | -3.1628E+01 | 1.1506E+01 |
| 6 | -9.2978 | -3.8017E-01 | 2.2958E-01 | -1.0056E+00 | 1.8879E+00 | -1.2728E+00 | 3.122E-01 | -3.7968E-02 |
| 7 | -0.1761 | -1.3521E-01 | -2.7973E-01 | 4.8745E-01 | -4.7526E-01 | 3.4418E-01 | -2.6183E-01 | 8.7605E-02 |
| 8 | -30 | 1.3762E-01 | -3.032E-01 | 5.3275E-01 | -4.6642E-01 | 1.2412E-01 | 1.8066E-02 | -7.9881E-03 |
| 9 | -1.1296 | 1.514E-01 | -4.1634E-01 | 6.0204E-01 | -5.9194E-01 | 4.0023E-01 | -1.4625E-01 | 2.0994E-02 |
| 10 | -0.37484 | -3.0961E-01 | 9.1606E-03 | 2.5548E-02 | 6.6908E-03 | -8.5672E-03 | -2.3554E-03 | 1.42E-03 |
| 11 | -3.3283 | -1.3591E-01 | 4.8657E-02 | -9.5843E-03 | 4.8556E-04 | 3.1121E-05 | 1.3461E-07 | -2.073E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 68.59 | mm | 0.549 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.18 | mm | 0.201 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
