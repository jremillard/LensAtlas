# Miniature camera lens, 5 elements, 3.4 mm, f/2.01

- lens: US9201215B2/embodiment-6
- source: US9201215B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.01
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.4 mm at f/2.01, with a
half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.259 | air | stop |
| 2 | 1.346 | 0.564 | 1.565 / 57.5 | element 1, asphere |
| 3 | 17.353 | 0.045 | air | asphere |
| 4 | -7.183 | 0.21 | 1.64 / 23.3 | element 2, asphere |
| 5 | 14.366 | 0.393 | air | asphere |
| 6 | -8.69 | 0.356 | 1.565 / 57.5 | element 3, asphere |
| 7 | -11.392 | 0.271 | air | asphere |
| 8 | -2.557 | 0.328 | 1.64 / 23.3 | element 4, asphere |
| 9 | -3.533 | 0.059 | air | asphere |
| 10 | 1.675 | 0.918 | 1.565 / 57.5 | element 5, asphere |
| 11 | 1.492 | 0.467 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18314 | -3.6905E-02 | 2.0194E-01 | -9.7098E-01 | 2.0238E+00 | -2.156E+00 | 7.7437E-01 | 0 |
| 3 | -0.062722 | -6.2284E-02 | -6.4972E-01 | 3.0537E+00 | -6.3663E+00 | 6.2276E+00 | -2.3691E+00 | 0 |
| 4 | -19.792 | -3.0258E-03 | -2.1119E-01 | 2.0368E+00 | -4.8514E+00 | 5.2506E+00 | -2.0473E+00 | 0 |
| 5 | 3 | 9.1349E-02 | 1.8595E-01 | -2.0511E-01 | 6.5971E-01 | -1.2284E+00 | 1.0017E+00 | 0 |
| 6 | -14.853 | -1.4691E-01 | -2.2656E-01 | -1.988E+00 | 1.2685E+01 | -3.0723E+01 | 3.4724E+01 | -1.5092E+01 |
| 7 | -2.6157 | 1.4746E-01 | -1.0445E+00 | 8.643E-01 | 1.2899E+00 | -3.6649E+00 | 3.2998E+00 | -1.0216E+00 |
| 8 | -5.3142 | 9.2923E-01 | -1.8638E+00 | 1.868E+00 | -1.246E+00 | 5.2024E-01 | -1.2923E-01 | 1.8359E-02 |
| 9 | 1.5868 | 5.0376E-01 | -6.676E-01 | 3.4999E-01 | -3.951E-02 | -4.0951E-02 | 1.8617E-02 | -2.4751E-03 |
| 10 | -1.4261 | -3.5512E-01 | 1.1174E-01 | 1.0129E-02 | -1.2626E-02 | 2.2287E-03 | 3.094E-05 | -3.1623E-05 |
| 11 | -3.9026 | -1.7581E-01 | 1.0892E-01 | -6.216E-02 | 2.4814E-02 | -6.1618E-03 | 8.2935E-04 | -4.544E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.46 | mm | 0.0597 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -68.07 | mm | 0.545 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.65 | mm | 0.133 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 29.67 | mm | 0.237 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
