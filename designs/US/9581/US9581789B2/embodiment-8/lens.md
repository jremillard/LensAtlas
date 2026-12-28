# Miniature camera lens, 5 elements, 5.39 mm, f/2.8

- lens: US9581789B2/embodiment-8
- source: US9581789B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 2.8
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.39 mm at f/2.8, with a half field of 22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.429 | 0.684 | 1.544 / 55.9 | element 1, asphere |
| 2 | -77.885 | 0.01 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | -39.429 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.913 | 0.703 | air | asphere |
| 6 | 4.201 | 0.398 | 1.639 / 23.5 | element 3, asphere |
| 7 | 7.413 | 0.555 | air | asphere |
| 8 | -2.35 | 0.4 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.173 | 0.488 | air | asphere |
| 10 | -8.155 | 0.401 | 1.535 / 55.7 | element 5, asphere |
| 11 | 3.656 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.5467 | 2.5418E-01 | -2.4437E-01 | 2.088E-01 | -1.8718E-01 | 7.7978E-02 | -1.8478E-02 |
| 2 | 10.013 | -2.354E-01 | 6.1158E-01 | -1.3574E+00 | 2.1793E+00 | -1.9165E+00 | 6.5028E-01 |
| 4 | 69.603 | -2.1386E-01 | 8.9229E-01 | -1.874E+00 | 3.1607E+00 | -2.8719E+00 | 1.0092E+00 |
| 5 | 10.035 | -4.9082E-02 | 3.3411E-01 | -2.7399E-01 | -1.5385E-01 | 1.255E+00 | -1.3476E+00 |
| 6 | -24.36 | -7.791E-02 | -1.2983E-01 | 6.0743E-01 | -4.4051E-01 | 9.1836E-02 | 0 |
| 7 | -39.936 | -1.6815E-01 | -6.1882E-02 | 2.4615E-01 | 2.0401E-01 | -1.8775E-01 | 0 |
| 8 | 2.2456 | 1.0473E-01 | -9.0265E-01 | 4.739E-01 | 1.6123E+00 | -2.0464E+00 | 6.9585E-01 |
| 9 | -14.124 | 3.4598E-01 | -1.0408E+00 | 1.3353E+00 | -8.4742E-01 | 2.641E-01 | -3.2895E-02 |
| 10 | -30.237 | 9.1088E-02 | -1.3897E-01 | 1.1706E-01 | -5.3348E-02 | 1.2249E-02 | -1.154E-03 |
| 11 | -90 | -5.8393E-02 | 2.9158E-02 | -5.8927E-03 | -7.2236E-05 | -2.6351E-07 | 1.7284E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.47 | mm | 0.116 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.1 | mm | 0.161 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.66 | mm | 0.0373 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
