# Wide-angle lens, 6 elements, 2.54 mm, f/1.89

- lens: US10330891B2/embodiment-5
- source: US10330891B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 1.89
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.54 mm at f/1.89, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.75 | 0.412 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.384 | 0.066 | air | asphere |
| 3 | infinity | 0.108 | air | stop |
| 4 | -7.437 | 0.362 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.471 | 0.03 | air | asphere |
| 6 | 22.963 | 0.245 | 1.66 / 20.4 | element 3, asphere |
| 7 | 4.181 | 0.115 | air | asphere |
| 8 | 2.698 | 0.27 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.618 | 0.216 | air | asphere |
| 10 | -2.282 | 0.811 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.675 | 0.04 | air | asphere |
| 12 | 2.264 | 0.5 | 1.583 / 30.2 | element 6, asphere |
| 13 | 0.653 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3509 | 2.0407E-03 | -1.5311E-01 | 4.4213E-01 | -8.3069E-01 | 4.6457E-01 | 0 | 0 |
| 2 | -41.205 | 9.733E-03 | -4.5218E-02 | -5.3666E-01 | 7.3645E-01 | 0 | 0 | 0 |
| 4 | 28.589 | -8.4349E-02 | -2.1297E-01 | 1.6985E-01 | -2.5003E-01 | 0 | 0 | 0 |
| 5 | -3.0288 | -4.748E-01 | 9.7456E-01 | -3.0807E+00 | 5.09E+00 | -3.8918E+00 | 0 | 0 |
| 6 | -80.646 | -4.7314E-01 | 1.1754E+00 | -4.4916E+00 | 7.7637E+00 | -6.389E+00 | 0 | 0 |
| 7 | -42.603 | -2.4028E-01 | 5.4001E-01 | -1.4776E+00 | 2.0439E+00 | -1.7119E+00 | 6.6847E-01 | 0 |
| 8 | -27.726 | -4.2124E-01 | 1.5364E-01 | -9.8882E-02 | -5.7366E-02 | 3.8948E-01 | -1.9578E-01 | 0 |
| 9 | -13.062 | -2.1776E-01 | 2.4565E-02 | 8.7339E-03 | 6.7631E-02 | -2.1896E-01 | 1.2259E-01 | 0 |
| 10 | -1.9707 | 9.9938E-04 | 1.9611E-01 | -7.5322E-01 | 1.6383E+00 | -2.0165E+00 | 1.209E+00 | -2.7159E-01 |
| 11 | -1.4588 | 1.5454E-01 | -2.1761E-01 | -2.1552E-01 | 6.7642E-01 | -6.3293E-01 | 2.9289E-01 | -5.3969E-02 |
| 12 | -89.802 | 4.2992E-02 | -2.5011E-01 | 2.316E-01 | -1.0894E-01 | 2.3487E-02 | -1.1284E-03 | -1.7368E-04 |
| 13 | -5.0501 | -6.3516E-02 | 6.2235E-03 | 6.8251E-03 | -3.9389E-03 | 9.0671E-04 | -1.0116E-04 | 4.5113E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.08 | mm | 0.0406 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.64 | mm | 0.0531 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.79 | mm | 0.0623 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 866.84 | mm | 6.93 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.78 | mm | 0.0142 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 858.197): element 4 is almost afocal (f4 866.84), so
  the rounded radii give 858; too coarse.
