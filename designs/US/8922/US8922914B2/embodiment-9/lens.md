# Miniature camera lens, 4 elements, 2.26 mm, f/2.45

- lens: US8922914B2/embodiment-9
- source: US8922914B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.26
- f_number: 2.45
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.26 mm at f/2.45, with a half field
of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop |
| 2 | 1.215 | 0.447 | 1.544 / 55.9 | element 1, asphere |
| 3 | 22.55 | 0.199 | air | asphere |
| 4 | -5.396 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.695 | 0.156 | air | asphere |
| 6 | -14.203 | 0.72 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.418 | 0.05 | air | asphere |
| 8 | -8.685 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.514 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.17682 | -4.364E-02 | 2.0635E-02 | -8.0816E-01 | -1.8419E+00 | 1.3761E+01 | -4.5945E+01 | 0 |
| 3 | -55.095 | -4.0836E-01 | -1.3413E-02 | -6.7669E+00 | 2.6031E+01 | -6.7077E+01 | 5.6057E+01 | 0 |
| 4 | 75.69 | -1.0727E+00 | -1.9872E-01 | -1.6579E+00 | -8.2797E+00 | 2.7189E+01 | 0 | 0 |
| 5 | -68.696 | -3.7065E-01 | -2.7882E-01 | -4.4323E-01 | 2.8455E+00 | -3.474E+00 | 0 | 0 |
| 6 | 88.36 | -2.7825E-01 | 2.0243E-01 | -2.8063E-01 | -8.2136E+00 | 2.634E+01 | -2.9199E+01 | 6.5501E+00 |
| 7 | -3.2888 | -6.9629E-01 | 1.1981E+00 | -2.0295E+00 | 1.3479E+00 | 1.2208E+00 | -3.0769E+00 | 2.2628E+00 |
| 8 | -1 | -1.112E-01 | -5.2461E-01 | 1.6958E+00 | -3.2922E+00 | 3.9537E+00 | -2.7262E+00 | 8.1259E-01 |
| 9 | -6.8555 | -3.618E-01 | 5.1991E-01 | -7.3732E-01 | 6.9143E-01 | -4.0778E-01 | 1.3297E-01 | -1.7651E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.26 | mm | 0.00904 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.82 | mm | 0.00656 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
