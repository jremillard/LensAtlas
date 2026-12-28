# Miniature camera lens, 2 elements, 2.88 mm, f/2.8

- lens: US9019631B2/embodiment-6
- source: US9019631B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.8
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 2 elements and 4 aspheric surfaces. The focal length is 2.88 mm at f/2.8, with a half field of
31.1 degrees.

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
- Half field: 31.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.063 | air | stop |
| 2 | 1.351 | 0.601 | 1.544 / 55.9 | element 1, asphere |
| 3 | 31.318 | 0.497 | air | asphere |
| 4 | 29.796 | 1.451 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.477 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.363 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.4332 | -8.963E-02 | 7.0199E-01 | -6.0871E+00 | 1.9161E+01 | -2.7566E+01 | 0 |
| 3 | -1 | -3.3025E-01 | -9.5569E-02 | -8.7432E-01 | -1.3199E-01 | 1.3923E-01 | 0 |
| 4 | 50 | -4.2473E-01 | 5.861E-01 | -5.943E+00 | 1.7413E+01 | -2.5525E+01 | 0 |
| 5 | -25.525 | -2.4536E-03 | -8.9757E-03 | -1.8666E-02 | 1.3224E-02 | -4.4429E-03 | 6.537E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
