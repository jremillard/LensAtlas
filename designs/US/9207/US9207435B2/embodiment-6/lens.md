# Miniature camera lens, 5 elements, 3.76 mm, f/2.1

- lens: US9207435B2/embodiment-6
- source: US9207435B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.1
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.76 mm at f/2.1, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.297 | air | stop |
| 2 | 1.332 | 0.562 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.792 | 0.14 | air | asphere |
| 4 | -3.038 | 0.2 | 1.632 / 23.4 | element 2, asphere |
| 5 | -8.429 | 0.337 | air | asphere |
| 6 | 7.4 | 0.298 | 1.64 / 23.3 | element 3, asphere |
| 7 | 9.729 | 0.56 | air | asphere |
| 8 | -12.056 | 0.355 | 1.632 / 23.4 | element 4, asphere |
| 9 | 31.023 | 0.1 | air | asphere |
| 10 | 2.009 | 0.917 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.487 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0011418 | -3.0285E-02 | 1.2421E-01 | -3.732E-01 | 5.1006E-01 | -4.1335E-01 | 4.1498E-02 | 0 |
| 3 | -1 | -4.3728E-02 | -3.468E-01 | 1.1496E+00 | -2.1985E+00 | 2.0141E+00 | -7.1908E-01 | 0 |
| 4 | -14.956 | -4.6482E-02 | 8.3154E-02 | 6.9764E-01 | -1.8239E+00 | 2.0208E+00 | -7.5267E-01 | 0 |
| 5 | -23.704 | 3.4873E-02 | 2.5819E-01 | 6.6608E-03 | 5.178E-02 | -3.7951E-01 | 5.3072E-01 | 0 |
| 6 | -30 | -2.1418E-01 | -2.2812E-01 | -1.0228E-01 | 3.1619E+00 | -8.9927E+00 | 1.0256E+01 | -4.1666E+00 |
| 7 | -30 | -1.6868E-01 | -9.5857E-03 | -8.4282E-01 | 2.9916E+00 | -4.5466E+00 | 3.3032E+00 | -9.0443E-01 |
| 8 | 0.93298 | 3.6295E-01 | -7.3926E-01 | 7.8023E-01 | -5.9882E-01 | 2.6367E-01 | -6.1544E-02 | 6.968E-03 |
| 9 | -1 | 1.4248E-01 | -2.0075E-01 | 1.1847E-01 | -5.8052E-02 | 2.09E-02 | -4.1911E-03 | 3.3448E-04 |
| 10 | -1.6714 | -3.8408E-01 | 2.5401E-01 | -1.0117E-01 | 2.608E-02 | -4.1747E-03 | 3.7685E-04 | -1.4739E-05 |
| 11 | -4.1055 | -1.693E-01 | 1.0709E-01 | -5.41E-02 | 1.7629E-02 | -3.3697E-03 | 3.4166E-04 | -1.4087E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.63 | mm | 0.061 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 46.01 | mm | 0.368 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.69 | mm | 0.11 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -27.62 | mm | 0.221 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
