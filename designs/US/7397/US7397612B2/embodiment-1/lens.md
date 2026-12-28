# Miniature camera lens, 3 elements, 2.32 mm, f/2.3

- lens: US7397612B2/embodiment-1
- source: US7397612B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: 2.3
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical system for taking
image". It has 3 elements and 6 aspheric surfaces. The focal length is 2.32 mm at f/2.3, with a half
field of 29.3 degrees.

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
- Half field: 29.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.35732 | 2.566 | 1.583 / 30.2 | element 1, asphere |
| 2 | 0.63578 | 0.504 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 3.3306 | 0.8 | 1.543 / 60.3 | element 2, asphere |
| 5 | -0.79612 | 0.07 | air | asphere |
| 6 | -0.94612 | 0.509 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.94544 | 0.7 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.1 |  |
| 9 | infinity | 0.5 | air |  |
| 10 | infinity | 0.5 | 1.497 / 81.6 |  |
| 11 | infinity | 0.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.2116E-04 | 1.78461E-03 | -5.18023E-04 | 7.4124E-05 | 0 | 0 |
| 2 | -0.907099 | 4.96825E-01 | 7.77828E-01 | 1.24805E+00 | 5.07108E+00 | -2.03344E-06 | 0 |
| 4 | 0 | -1.50601E-01 | -4.05584E-02 | -7.43785E-01 | 1.14642E+00 | 4.17264E-01 | -1.76854E+00 |
| 5 | -0.508201 | 1.98434E-02 | 5.52466E-01 | -1.35823E+00 | 1.10492E+00 | -1.00791E-02 | 0 |
| 6 | 0 | 1.58606E-01 | 5.63126E-01 | -1.20772E-02 | 1.51556E-01 | 0 | 0 |
| 7 | -1.12459 | -1.90327E-02 | 1.921E-02 | 1.80596E-01 | 5.8037E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.54 | mm | 0.0763 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
