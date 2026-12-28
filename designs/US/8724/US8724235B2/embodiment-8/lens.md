# Miniature camera lens, 3 elements, 1.97 mm, f/2.6

- lens: US8724235B2/embodiment-8
- source: US8724235B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.97 mm at f/2.6, with a half field of
35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0765 | 0.483 | 1.592 / 68.4 | element 1, asphere |
| 2 | -0.93619 | -0.088 | air | asphere |
| 3 | infinity | 0.535 | air | stop |
| 4 | -0.51215 | 0.266 | 1.65 / 21.4 | element 2, asphere |
| 5 | -0.73577 | 0.204 | air | asphere |
| 6 | 1.37924 | 0.522 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.12367 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -50 | -6.29338E-01 | -1.74102E+00 | 4.47625E+00 | -2.15851E+01 | 2.02833E+01 | -1.3319E+02 | 3.62824E+01 |
| 2 | -2.26489 | -7.33187E-01 | 5.13049E-01 | -3.06455E+00 | 5.77398E+00 | -4.31752E-03 | -1.46215E-02 | -1.29645E-02 |
| 4 | -3.93487 | -1.31302E+00 | 6.73662E+00 | 2.6529E+01 | -1.69257E+02 | 2.33924E+02 | -4.51995E-03 | -7.38459E-02 |
| 5 | -2.21794 | -3.73824E-02 | -3.44497E-02 | 9.25542E+00 | 2.53323E+01 | -1.74577E+02 | 2.4234E+02 | -7.57803E+01 |
| 6 | -4.08124 | -9.73808E-01 | 1.07319E+00 | -6.84187E-01 | 4.72371E-01 | -8.99275E-02 | -2.82926E-01 | -5.7098E-01 |
| 7 | -3.78484 | -5.20099E-01 | 4.87534E-01 | -2.76689E-01 | 2.15738E-02 | 3.95629E-02 | 2.64706E-03 | -1.57071E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.88 | mm | 0.039 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -39.32 | mm | 0.315 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
