# Miniature camera lens, 6 elements, 4.28 mm, f/1.78

- lens: US10627602B2/embodiment-6
- source: US10627602B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 1.78
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 4.28 mm at f/1.78, with a half field of 37.1 degrees.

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
| 1 | infinity | -0.546 | air | stop |
| 2 | 1.621 | 0.709 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.652 | 0.113 | air | asphere |
| 4 | 2.968 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.089 | 0.361 | air | asphere |
| 6 | infinity | 0.036 | air |  |
| 7 | 8.313 | 0.493 | 1.544 / 55.9 | element 3, asphere |
| 8 | -21.415 | 0.461 | air | asphere |
| 9 | -2.908 | 0.34 | 1.639 / 23.5 | element 4, asphere |
| 10 | -2.947 | 0.05 | air | asphere |
| 11 | 2.437 | 0.398 | 1.544 / 55.9 | element 5, asphere |
| 12 | 2.851 | 0.423 | air | asphere |
| 13 | 4.106 | 0.424 | 1.639 / 23.5 | element 6, asphere |
| 14 | 1.698 | 0.35 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36124 | 1.0415E-02 | 1.0483E-02 | -1.0622E-02 | 1.5147E-02 | -8.8152E-03 | 2.7202E-03 | 0 |
| 3 | -65.887 | -3.6971E-02 | 5.4835E-02 | -8.2197E-03 | -2.7709E-02 | 2.8013E-02 | -9.2374E-03 | 0 |
| 4 | -6.6478 | -2.0269E-01 | 2.3745E-01 | -6.9209E-02 | -7.8103E-02 | 8.5224E-02 | -2.7867E-02 | 0 |
| 5 | -1.272 | -1.309E-01 | 1.7656E-01 | 5.7095E-03 | -1.1273E-01 | 9.1921E-02 | -1.815E-02 | 0 |
| 7 | 41.282 | -5.9029E-02 | -3.2194E-02 | 1.0599E-01 | -2.3527E-01 | 2.808E-01 | -1.786E-01 | 4.6968E-02 |
| 8 | -46.334 | -3.4331E-02 | -4.0673E-02 | 6.3012E-02 | -1.1605E-01 | 1.0799E-01 | -5.5383E-02 | 1.2131E-02 |
| 9 | -13.755 | -1.7802E-02 | -4.4655E-02 | 7.0619E-02 | -7.9213E-02 | 4.9856E-02 | -2.0049E-02 | 3.5334E-03 |
| 10 | -9.92 | -1.0941E-01 | 7.1493E-02 | -3.0897E-02 | 1.4569E-02 | -4.086E-03 | 4.2036E-04 | 0 |
| 11 | -1.5655 | -1.1819E-01 | 1.9677E-02 | -3.6497E-02 | 2.7575E-02 | -8.3252E-03 | 1.15E-03 | -6.0971E-05 |
| 12 | -1.5818 | -1.3738E-03 | -6.5913E-02 | 3.9679E-02 | -1.307E-02 | 2.4164E-03 | -2.2826E-04 | 8.485E-06 |
| 13 | -27.652 | -2.7314E-01 | 2.0519E-01 | -8.8477E-02 | 2.2471E-02 | -3.2909E-03 | 2.5828E-04 | -8.4423E-06 |
| 14 | -11.03 | -1.4328E-01 | 7.8311E-02 | -3.0141E-02 | 7.2384E-03 | -1.0194E-03 | 7.6972E-05 | -2.3948E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.94 | mm | 0.0955 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.08 | mm | 0.0886 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 144.09 | mm | 1.15 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 23.03 | mm | 0.184 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
