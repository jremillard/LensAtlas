# Miniature camera lens, 5 elements, 2.71 mm, f/2.4

- lens: US8605368B2/embodiment-2
- source: US8605368B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 2.4
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.71 mm at f/2.4, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.164 | air | stop |
| 2 | 1.00604 | 0.461 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.2076 | 0.14 | air | asphere |
| 4 | -5.4324 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | -100 | 0.2 | air | asphere |
| 6 | 25.5327 | 0.23 | 1.65 / 21.4 | element 3, asphere |
| 7 | -100 | 0.126 | air | asphere |
| 8 | -2.74749 | 0.445 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.80668 | 0.347 | air | asphere |
| 10 | -1.60316 | 0.245 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.56625 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.8165 | 4.88696E-01 | -5.62283E-01 | 1.69554E+00 | -2.62932E+00 | -3.56335E-01 | -3.31404E-01 |
| 3 | -13.8645 | -1.28972E-01 | -1.7359E-01 | -2.44337E+00 | 1.17893E+00 | -3.12162E+00 | 2.22908E+00 |
| 4 | -1 | -3.59258E-01 | -4.94946E-01 | 5.24865E-01 | -4.09148E+00 | 7.69165E+00 | -4.23425E+00 |
| 5 | -1 | -1.11831E-01 | 1.34311E-01 | 4.35266E-01 | 4.85202E-01 | 2.83455E+00 | 4.43961E-01 |
| 6 | -1 | -1.90817E-01 | -1.0835E-01 | 6.96752E-01 | -1.30175E+00 | 4.92118E-01 | 1.50765E-01 |
| 7 | -1 | -7.36458E-02 | -2.38171E-01 | 4.63221E-01 | -3.3765E-01 | 2.92354E-01 | -2.17507E-01 |
| 8 | 0.0322056 | 1.00605E-01 | 1.44888E-01 | -8.27869E-01 | 1.50885E+00 | -1.0881E+00 | 2.59343E-01 |
| 9 | -3.92231 | -1.61581E-01 | 4.77664E-01 | -4.45904E-01 | 3.02489E-01 | -1.26237E-01 | 1.79379E-02 |
| 10 | -13.2062 | -1.71357E-01 | -1.55167E-02 | 5.63002E-02 | -4.17553E-03 | -2.77007E-03 | -4.16677E-04 |
| 11 | -15.717 | -1.30605E-01 | 5.22063E-02 | -2.51114E-02 | 7.51976E-03 | -1.47072E-03 | 1.10518E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.0108 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.85 | mm | 0.0708 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.33 | mm | 0.251 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.94 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
