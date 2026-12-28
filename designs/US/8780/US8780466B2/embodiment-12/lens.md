# Miniature camera lens, 5 elements, 1.95 mm, f/2.4

- lens: US8780466B2/embodiment-12
- source: US8780466B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 2.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.95 mm at f/2.4, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.022 | air | stop |
| 2 | 1.893 | 0.305 | 1.53 / 55.8 | element 1, asphere |
| 3 | -20.833 | 0.038 | air | asphere |
| 4 | 3.383 | 0.237 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.869 | 0.13 | air | asphere |
| 6 | -6.408 | 0.445 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.847 | 0.087 | air | asphere |
| 8 | -0.448 | 0.24 | 1.632 / 23.4 | element 4, asphere |
| 9 | -0.799 | 0.03 | air | asphere |
| 10 | 0.474 | 0.288 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.456 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6471 | -5.085E-02 | -3.289E-01 | -3.1315E+00 | 1.7056E+01 | -1.5425E+01 | -1.4416E+01 | 0 |
| 3 | 20 | -7.9328E-01 | 2.5218E-01 | 2.6375E+00 | -9.1995E+00 | 1.407E+01 | 6.9803E+01 | 0 |
| 4 | -14.325 | -9.7552E-01 | -1.286E-01 | 2.2706E+00 | -4.2026E+00 | 6.8758E+00 | -9.9636E+00 | 0 |
| 5 | 14.671 | -7.55E-01 | -2.2353E-01 | -3.036E-01 | -3.0544E-01 | -1.6828E+00 | 4.5761E-01 | 0 |
| 6 | 16.243 | -2.8928E-01 | -3.0029E-01 | 5.2963E-01 | 9.6134E-01 | 2.5288E+00 | -3.8765E+00 | -1.4026E+00 |
| 7 | -0.12233 | -1.6609E-01 | 3.9933E-01 | -8.4259E-01 | 1.2082E+00 | 4.9176E+00 | -9.1884E-01 | 0 |
| 8 | -4.0044 | -3.7924E-01 | -4.4298E-01 | 2.0173E+00 | -6.1436E-01 | 1.8775E+00 | 2.4626E+00 | -5.8025E+00 |
| 9 | -0.97067 | 6.6011E-01 | -7.812E-01 | 3.9348E-01 | 8.6335E-01 | 2.8938E-01 | -1.0821E-01 | -4.43E-02 |
| 10 | -3.2906 | -4.4843E-01 | 9.2671E-02 | -1.4444E-01 | 7.3495E-03 | 1.1135E-01 | 1.6824E-01 | -1.3794E-01 |
| 11 | -2.5082 | -4.0693E-01 | 2.0462E-01 | -5.8224E-02 | -8.2144E-03 | -3.2535E-03 | 5.0877E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -37.27 | mm | 0.298 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
