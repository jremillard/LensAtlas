# Miniature camera lens, 4 elements, 2.3 mm, f/1.31

- lens: US11662551B2/embodiment-13
- source: US11662551B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- f_number: 1.31
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.3 mm at f/1.31, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.077 | air | stop |
| 2 | 2.885 | 0.941 | 1.639 / 23.5 | element 1, asphere |
| 3 | 6.592 | 0.227 | air | asphere |
| 4 | 1.11 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.391 | 0.149 | air | asphere |
| 6 | infinity | 0.292 | air |  |
| 7 | -1.641 | 0.594 | 1.639 / 23.5 | element 3, asphere |
| 8 | -0.96 | 0.025 | air | asphere |
| 9 | 1.171 | 0.421 | 1.639 / 23.5 | element 4, asphere |
| 10 | 0.768 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -90 | 4.4267E-01 | -2.1593E+00 | 7.7369E+00 | -1.8121E+01 | 2.5214E+01 | -1.8869E+01 | 5.8258E+00 |
| 3 | 0 | -2.9181E-01 | 1.8166E-03 | 6.181E-01 | -1.5611E+00 | 1.9832E+00 | -1.3104E+00 | 3.6346E-01 |
| 4 | 0 | -2.9253E-01 | 3.4066E-01 | -6.7219E+00 | 2.6023E+01 | -6.1569E+01 | 9.1688E+01 | -8.1397E+01 |
| 5 | 0 | 2.1555E-01 | -8.007E-01 | -1.3542E+00 | 6.1767E+00 | -9.6871E+00 | 8.4526E+00 | -4.4194E+00 |
| 7 | -2.2569 | 2.7742E-01 | -8.4258E-02 | -1.0119E+00 | 4.3433E+00 | -7.7697E+00 | 7.384E+00 | -3.8263E+00 |
| 8 | -1 | 2.5187E-01 | -6.1894E-01 | 7.835E-01 | 9.0423E-01 | -4.7763E+00 | 7.4693E+00 | -5.756E+00 |
| 9 | -0.95685 | -2.9633E-01 | -1.9506E-01 | 7.9593E-01 | -1.1966E+00 | 1.0567E+00 | -5.7315E-01 | 1.8534E-01 |
| 10 | -1 | -7.3286E-01 | 8.4E-01 | -8.8777E-01 | 7.0844E-01 | -3.9903E-01 | 1.5156E-01 | -3.6716E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 3.9135E+01 | -7.8492E+00 |
| 5 | 1.3081E+00 | -1.6782E-01 |
| 7 | 9.6695E-01 | -8.0741E-02 |
| 8 | 2.195E+00 | -3.3027E-01 |
| 9 | -3.2375E-02 | 2.3224E-03 |
| 10 | 5.1003E-03 | -3.0762E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.31 | mm | 0.0585 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.45 | mm | 0.0516 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
