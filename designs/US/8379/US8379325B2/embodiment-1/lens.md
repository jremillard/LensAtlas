# Miniature camera lens, 5 elements, 3.22 mm, f/2.7

- lens: US8379325B2/embodiment-1
- source: US8379325B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.7
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.22 mm at f/2.7, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41445 | 0.432 | 1.544 / 55.9 | element 1, asphere |
| 2 | -4.6533 | -0.017 | air | asphere |
| 3 | infinity | 0.085 | air | stop |
| 4 | -8.2555 | 0.245 | 1.633 / 23.4 | element 2, asphere |
| 5 | 5.6853 | 0.399 | air | asphere |
| 6 | -1.78544 | 0.225 | 1.633 / 23.4 | element 3, asphere |
| 7 | -2.2083 | 0.256 | air | asphere |
| 8 | -0.93725 | 0.392 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.32643 | 0.05 | air | asphere |
| 10 | 1.09798 | 0.744 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.12179 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.464 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.220109 | -3.50831E-02 | -1.65382E-01 | 7.12907E-02 | -4.93093E-01 | -1.58503E-01 | 0 | 0 |
| 2 | -1.19194 | -6.54002E-02 | -1.48691E-02 | -2.9324E-01 | 4.47584E-02 | 4.56503E-02 | 0 | 0 |
| 4 | -1 | 2.47996E-02 | 2.66687E-01 | -4.99135E-01 | 7.07399E-01 | -1.89334E-02 | 0 | 0 |
| 5 | -13.9142 | -3.07437E-02 | 3.9802E-02 | 2.13379E-02 | -7.4304E-01 | 5.17121E-01 | 0 | 0 |
| 6 | 4.4382 | -2.3749E-01 | -2.54444E-01 | 9.49234E-01 | -1.17545E+00 | 1.5618E+00 | 0 | 0 |
| 7 | -23.361 | -2.20145E-01 | -7.47989E-02 | 1.61514E-01 | 2.41616E-01 | 4.21366E-02 | 0 | 0 |
| 8 | -11.8116 | 1.97501E-02 | -1.54201E-01 | -4.69285E-03 | 9.71618E-02 | -2.87509E-02 | -4.24109E-03 | 0 |
| 9 | -1.70417 | -6.38566E-02 | -2.6919E-03 | 9.27023E-02 | -4.17216E-02 | 1.24185E-02 | -5.5848E-03 | 0 |
| 10 | -8.75883 | -2.58551E-01 | 1.32994E-01 | -2.26425E-02 | 1.72591E-04 | -2.10626E-03 | 8.39326E-04 | -5.15434E-05 |
| 11 | -5.44621 | -1.40314E-01 | 6.32863E-02 | -2.32857E-02 | 4.00653E-03 | 1.28167E-04 | -1.66521E-04 | 1.62867E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.56 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.1 | mm | 0.0728 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.91 | mm | 0.0633 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
