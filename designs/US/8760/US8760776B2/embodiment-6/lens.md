# Miniature camera lens, 4 elements, 1.81 mm, f/2.45

- lens: US8760776B2/embodiment-6
- source: US8760776B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.81
- f_number: 2.45
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 1.81 mm
at f/2.45, with a half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.095 | air | stop |
| 2 | 0.70085 | 0.315 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.49153 | 0.115 | air | asphere |
| 4 | 11.1253 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.95787 | 0.166 | air | asphere |
| 6 | -2.50435 | 0.406 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.46188 | 0.074 | air | asphere |
| 8 | 17.924917 | 0.207 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.501834 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.291588 | 1.62026E-01 | -7.86714E-02 | 5.93442E+00 | -2.76003E+01 | 0 | 0 | 0 |
| 3 | -16.34 | -1.38931E-01 | -4.54431E+00 | 2.79725E+01 | -1.42257E+02 | 0 | 0 | 0 |
| 4 | -58.5214 | -1.11385E+00 | -6.32772E+00 | 2.33079E+01 | -1.46006E+01 | -2.93278E+02 | 0 | 0 |
| 5 | 15.0392 | -4.63535E-01 | -2.77733E+00 | 7.00915E+00 | 0 | 0 | 0 | 0 |
| 6 | 13.2059 | 4.85049E-01 | -7.88033E-01 | 3.83175E+01 | -3.84379E+02 | 1.6985E+03 | -3.84837E+03 | 3.17423E+03 |
| 7 | -4.02199 | -7.47856E-01 | 2.09657E+00 | 1.7259E+01 | -4.76548E+01 | -2.89217E+01 | 1.84516E+02 | -1.46483E+02 |
| 8 | -90 | -2.11213E+00 | 9.02075E+00 | -2.11917E+01 | 3.22501E+01 | -3.09301E+01 | 1.68441E+01 | -3.95848E+00 |
| 9 | -7.55064 | -1.24877E+00 | 3.8118E+00 | -8.55263E+00 | 1.26133E+01 | -1.17897E+01 | 6.24986E+00 | -1.40279E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.95 | mm | 0.0076 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
