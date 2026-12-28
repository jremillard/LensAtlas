# Miniature camera lens, 5 elements, 2.62 mm, f/2.2

- lens: US9097877B2/embodiment-2
- source: US9097877B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.2
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 2.62 mm at f/2.2,
with a half field of 43.6 degrees.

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
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.854 | 0.334 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1079.232 | -0.035 | air | asphere |
| 3 | infinity | 0.271 | air | stop |
| 4 | 3.254 | 0.402 | 1.544 / 55.9 | element 2, asphere |
| 5 | -10 | 0.195 | air | asphere |
| 6 | -0.885 | 0.505 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.832 | 0.035 | air | asphere |
| 8 | -2.889 | 0.3 | 1.64 / 23.3 | element 4, asphere |
| 9 | 10 | 0.05 | air | asphere |
| 10 | 1.14 | 0.724 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.395 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.2632 | -9.2262E-02 | -2.4628E-01 | 5.4802E-01 | -1.6062E+00 | -3.556E+00 | 1.5332E+01 | -1.4629E+01 |
| 2 | 1 | -2.7512E-01 | -3.6065E-01 | 3.5946E-01 | 3.7415E-01 | -3.4914E+00 | 4.1866E+00 | 1.1871E+00 |
| 4 | 1.5598 | -2.1548E-01 | -4.037E-01 | -2.4829E-02 | -1.2894E+00 | 3.172E-01 | 3.0033E+00 | -2.4468E+00 |
| 5 | 5 | 3.4078E-02 | -2.9418E-01 | -2.449E-01 | -2.5981E-02 | 2.8358E-01 | 7.9503E-02 | -3.6641E-01 |
| 6 | -3.6515 | -5.2746E-02 | 2.7298E-02 | -1.0722E-01 | 1.2856E-01 | 9.4731E-02 | 1.0074E-01 | -1.2094E-01 |
| 7 | -0.6802 | -1.019E-01 | 1.0476E-01 | -4.7345E-02 | 1.9267E-02 | 6.2094E-02 | 6.362E-02 | 4.3798E-02 |
| 8 | -1 | -4.1959E-01 | -5.9795E-02 | 1.5162E-01 | 9.8882E-02 | 2.4694E-02 | -1.1548E-02 | -2.777E-02 |
| 9 | -10 | -3.8416E-01 | 1.3681E-01 | 2.1735E-02 | 1.6792E-02 | 3.8128E-04 | -6.2648E-03 | -9.4264E-05 |
| 10 | -6.0111 | -2.2642E-02 | -1.0449E-01 | 8.5306E-02 | -2.993E-02 | 3.7528E-03 | 0 | 0 |
| 11 | -1.8915 | -1.0441E-01 | 1.8761E-02 | -4.7376E-04 | -6.1126E-04 | 5.5069E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.26 | mm | 0.0421 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.56 | mm | 0.0365 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.86 | mm | 0.0469 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.73 | mm | 0.0458 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
