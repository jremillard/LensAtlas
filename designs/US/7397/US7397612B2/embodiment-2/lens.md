# Miniature camera lens, 3 elements, 2.49 mm, f/2.5

- lens: US7397612B2/embodiment-2
- source: US7397612B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.5
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical system for taking
image". It has 3 elements and 6 aspheric surfaces. The focal length is 2.49 mm at f/2.5, with a half
field of 27.7 degrees.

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
- Half field: 27.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.33176 | 2.611 | 1.583 / 30.2 | element 1, asphere |
| 2 | 0.64018 | 0.453 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 3.5302 | 0.773 | 1.543 / 60.3 | element 2, asphere |
| 5 | -0.7959 | 0.116 | air | asphere |
| 6 | -0.93578 | 0.498 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.94228 | 0.7 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.1 |  |
| 9 | infinity | 0.5 | air |  |
| 10 | infinity | 0.5 | 1.497 / 81.6 |  |
| 11 | infinity | 0.239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.99044E-04 | 1.79458E-03 | -5.24468E-04 | 7.57863E-05 | 0 | 0 |
| 2 | -0.802095 | 4.98922E-01 | 1.14472E+00 | -4.4611E-01 | 1.3151E+01 | -2.39035E-06 | 0 |
| 4 | 0 | -1.28846E-01 | 1.01232E-01 | -3.98189E-01 | 7.7352E-01 | 4.17264E-01 | -1.76854E+00 |
| 5 | -0.492432 | 2.35415E-03 | 5.42696E-01 | -1.26943E+00 | 1.32146E+00 | -1.00794E-02 | 0 |
| 6 | 0 | 1.67401E-01 | 5.69381E-01 | -1.30602E-02 | 1.63696E-01 | 0 | 0 |
| 7 | -1.1594 | -1.53077E-02 | 1.36591E-02 | 1.69718E-01 | 5.31748E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.51 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.02 | mm | 0.0802 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
