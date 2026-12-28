# Miniature camera lens, 5 elements, 3.669 mm, f/2

- lens: US9696523B1/embodiment-2
- source: US9696523B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.669
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Newmax Technology Co., Ltd. from the patent "Optical imaging lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.669 mm at f/2, with a half field of
39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.26 | air |  |
| 2 | infinity | -0.26 | air | stop |
| 3 | 1.53 | 0.747 | 1.544 / 56 | element 1, asphere |
| 4 | -30.087 | 0.03 | air | asphere |
| 5 | 10.228 | 0.24 | 1.651 / 21.5 | element 2, asphere |
| 6 | 2.52 | 0.364 | air | asphere |
| 7 | 21.627 | 0.325 | 1.651 / 21.5 | element 3, asphere |
| 8 | 11.013 | 0.316 | air | asphere |
| 9 | -11.011 | 0.783 | 1.544 / 56 | element 4, asphere |
| 10 | -1.078 | 0.374 | air | asphere |
| 11 | -1.809 | 0.382 | 1.544 / 56 | element 5, asphere |
| 12 | 2.335 | 0.292 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -7.4064 | 2.4064E-01 | -2.2328E-01 | 1.6608E-01 | -3.805E-02 | -6.351E-02 | 2.636E-02 |
| 4 | 305.84 | -1.173E-01 | 5.2701E-01 | -1.0625E+00 | 6.92E-01 | 1.0041E-01 | -2.045E-01 |
| 5 | 106.24 | -1.4377E-01 | 7.1457E-01 | -1.3393E+00 | 9.3369E-01 | 4.3264E-02 | -2.2371E-01 |
| 6 | -2.704 | -2.395E-02 | 3.4061E-01 | -4.8589E-01 | 4.7101E-01 | -2.495E-01 | 1.0493E-01 |
| 7 | 317.05 | -2.0952E-01 | 1.2376E-01 | -1.5496E-01 | 1.3746E-01 | 4.7264E-02 | -9.223E-02 |
| 8 | -89.526 | -1.611E-01 | 8.5108E-02 | -8.597E-02 | 9.4458E-02 | -2.491E-02 | -5.08E-03 |
| 9 | -6.9693 | -6.994E-02 | 7.4813E-02 | -1.8888E-01 | 1.9439E-01 | -7.935E-02 | 1.11E-02 |
| 10 | -5.6263 | -2.4607E-01 | 3.7088E-01 | -4.0599E-01 | 2.438E-01 | -6.908E-02 | 7.304E-03 |
| 11 | -9.9648 | -3.712E-02 | -5.985E-02 | 4.7889E-02 | -1.316E-02 | 1.626E-03 | -7.71E-05 |
| 12 | -1.1857 | -1.3574E-01 | 4.8053E-02 | -1.327E-02 | 2.153E-03 | -1.8E-04 | 6.3E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.669 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.687 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.145 | mm | 0.0412 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.515 | mm | 0.276 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.127 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.807 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -5.20036), `f_element3` (calculated -34.8913):
  printed about 1% short of the d-line value of the table (flint elements), as for a shorter
  reference wavelength.
