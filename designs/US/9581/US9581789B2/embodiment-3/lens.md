# Miniature camera lens, 5 elements, 5.62 mm, f/2.55

- lens: US9581789B2/embodiment-3
- source: US9581789B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.62
- f_number: 2.55
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.62 mm at f/2.55, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.49 | 1.236 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.35 | -0.024 | air | asphere |
| 3 | infinity | 0.149 | air | stop |
| 4 | -4.136 | 0.316 | 1.65 / 21.5 | element 2, asphere |
| 5 | 4.156 | 0.256 | air | asphere |
| 6 | -14.932 | 0.47 | 1.65 / 21.5 | element 3, asphere |
| 7 | -4.859 | 0.069 | air | asphere |
| 8 | -3.367 | 0.407 | 1.544 / 55.9 | element 4, asphere |
| 9 | 10.259 | 0.54 | air | asphere |
| 10 | -10.836 | 0.836 | 1.544 / 55.9 | element 5, asphere |
| 11 | -32.677 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.676 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.9952 | 2.497E-01 | -2.3667E-01 | 2.5107E-01 | -1.9439E-01 | 9.4591E-02 | -2.0785E-02 |
| 2 | -76.59 | -7.5195E-02 | 1.3821E-01 | -5.6098E-02 | -4.7451E-02 | 2.4864E-02 | 3.3262E-04 |
| 4 | -39.205 | -3.065E-02 | 1.6642E-01 | 6.3159E-01 | -2.5639E+00 | 3.332E+00 | -1.5899E+00 |
| 5 | 3.2776 | 1.3626E-01 | 9.1059E-02 | 1.5167E+00 | -5.0579E+00 | 7.9639E+00 | -5.0041E+00 |
| 6 | 90 | -8.9615E-02 | 3.2912E-01 | -4.2788E-01 | 8.746E-01 | -6.8134E-01 | 0 |
| 7 | 14.559 | -3.7583E-01 | 1.5121E+00 | -3.6045E+00 | 4.7716E+00 | -2.4485E+00 | 0 |
| 8 | 0.52225 | -1.6299E-01 | 1.1775E+00 | -2.6956E+00 | 1.8034E+00 | 1.6532E+00 | -1.9676E+00 |
| 9 | 85.204 | 2.3483E-01 | 1.6431E-01 | -9.4764E-01 | 1.1987E+00 | -6.7235E-01 | 1.3754E-01 |
| 10 | 9.9992 | -5.9579E-03 | 6.787E-02 | -4.9557E-02 | 9.9877E-03 | 3.1498E-04 | -2.6707E-05 |
| 11 | -82.733 | -5.9319E-02 | 2.3825E-03 | 1.3335E-02 | -9.0049E-03 | 1.9292E-03 | -1.6427E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.62 | mm | 0.0225 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.14 | mm | 0.0251 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.87 | mm | 0.087 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -30.2 | mm | 0.242 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
