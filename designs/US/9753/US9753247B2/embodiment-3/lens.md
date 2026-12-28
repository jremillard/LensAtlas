# Miniature camera lens, 4 elements, 3.4 mm, f/2.8

- lens: US9753247B2/embodiment-3
- source: US9753247B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.8
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.4 mm at f/2.8, with a half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.052 | air | stop |
| 2 | 2.066 | 0.524 | 1.535 / 55.7 | element 1, asphere |
| 3 | -3.647 | 0.535 | air | asphere |
| 4 | -0.92 | 0.358 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.628 | 0.536 | air | asphere |
| 6 | 1.713 | 0.699 | 1.535 / 55.7 | element 3, asphere |
| 7 | 18.822 | 0.191 | air | asphere |
| 8 | -10.148 | 0.539 | 1.535 / 55.7 | element 4, asphere |
| 9 | 2.533 | 0.45 | air | asphere |
| 10 | infinity | 0.353 | 1.517 / 64.2 |  |
| 11 | infinity | 0.189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.9561 | -7.4601E-02 | -2.1734E-01 | 1.1927E-01 | -7.0874E-01 | 0 | 0 | 0 |
| 3 | 10.681 | -2.1818E-01 | -9.9711E-02 | 2.3289E-02 | -1.3242E-01 | 0 | 0 | 0 |
| 4 | -2.3458 | -3.5538E-01 | 4.1267E-01 | 1.7338E+00 | -1.876E+00 | -4.4144E+00 | 9.5114E+00 | -5.0148E+00 |
| 5 | -0.16533 | -9.548E-02 | 3.8957E-01 | 1.8543E-01 | -4.6752E-02 | -2.2935E-01 | -1.1063E-01 | 2.0142E-01 |
| 6 | -7.5501 | -2.0742E-02 | 1.2101E-02 | -2.3806E-03 | -8.065E-04 | 1.3954E-04 | 1.2182E-04 | -2.8495E-05 |
| 7 | 47.979 | -4.8452E-03 | -1.1735E-03 | 6.5865E-04 | 6.9302E-06 | -1.3555E-05 | -1.1356E-05 | -2.9766E-07 |
| 8 | 10.839 | -1.9736E-02 | 1.3789E-02 | 6.122E-04 | -2.5615E-04 | -9.171E-05 | -1.3566E-05 | 5.9053E-06 |
| 9 | 0.3473 | -8.6032E-02 | 1.4221E-02 | -2.6266E-04 | -3.9698E-04 | 2.2105E-05 | 1.3823E-05 | -2.8501E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.73 | mm | 0.0298 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
