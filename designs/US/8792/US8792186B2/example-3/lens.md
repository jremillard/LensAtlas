# Miniature camera lens, 3 elements, 1.7 mm, f/2.5

- lens: US8792186B2/example-3
- source: US8792186B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7
- f_number: 2.5
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.7 mm at f/2.5, with a half field of
37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.194 | 0.307 | 1.5351 / 56.1 | element 1, stop, asphere |
| 2 | -102.226 | 0.515 | air | asphere |
| 3 | -0.983 | 0.258 | 1.5351 / 56.1 | element 2, asphere |
| 4 | -0.899 | 0.026 | air | asphere |
| 5 | 0.636 | 0.334 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.522 | 0.27 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.175 | 7.502E-03 | 1.327E+00 | -2.634E+01 | 8.009E+01 | 3.973E+01 | 7.143E+02 | 0 |
| 2 | -3911000 | 8.092E-02 | -4.4E+00 | 1.353E+01 | -2.213E+01 | -1.271E+01 | -2.549E+01 | 0 |
| 3 | -20.52 | -1.06E-01 | 6.837E+00 | -9.128E+01 | 4.858E+02 | -1.486E+03 | 2.741E+03 | -2.32E+03 |
| 4 | 0.7532 | 1.177E+00 | -2.841E+00 | 6.766E-01 | 1.016E+01 | 6.084E+00 | 1.07E+01 | -2.042E+01 |
| 5 | -2.887 | -9.25E-01 | -6.394E-01 | 5.661E-01 | 2.338E+00 | -2.299E-01 | -1.546E+00 | -1.727E+00 |
| 6 | -2.155 | -1.029E+00 | 1.033E+00 | -5.304E-01 | -4.247E-02 | -1.399E-01 | 5.031E-01 | -2.824E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
