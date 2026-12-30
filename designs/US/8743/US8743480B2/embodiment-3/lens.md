# Wide-angle lens, 5 elements, 1.74 mm, f/2

- lens: US8743480B2/embodiment-3
- source: US8743480B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.74
- f_number: 2
- half_field_deg: 51.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.74 mm at f/2, with a
half field of 51.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.339 | 0.536 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.784 | 0.312 | air | asphere |
| 3 | -2.552 | 0.459 | 1.544 / 55.9 | element 2, asphere |
| 4 | -2.247 | -0.045 | air | asphere |
| 5 | infinity | 0.145 | air | stop |
| 6 | 41.021 | 0.96 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.811 | 0.322 | air | asphere |
| 8 | -0.365 | 0.257 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.927 | 0.108 | air | asphere |
| 10 | 0.609 | 0.523 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.353 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -17.867 | 4.042E-02 | -7.4473E-03 | -1.838E-04 | 1.4708E-03 | -5.0119E-04 | 6.143E-05 | 0 |
| 2 | -14.319 | 8.9781E-02 | -8.3315E-02 | 7.6879E-02 | -4.2216E-02 | 1.2715E-02 | -1.4999E-03 | 0 |
| 3 | -13.226 | 1.9807E-01 | -1.2968E+00 | 3.9702E+00 | -6.2798E+00 | 3.9352E+00 | 6.9211E-10 | 0 |
| 4 | -20 | -1.2426E-01 | 1.1205E+00 | -8.2112E+00 | 1.7385E+01 | 3.9568E+00 | 1.6595E-09 | 0 |
| 6 | -1 | -9.2555E-02 | 6.4755E-01 | -1.1413E+01 | 3.979E+01 | -6.6614E+01 | 5.6571E+01 | 0 |
| 7 | -7.11122 | -1.3189E+00 | 3.0021E+00 | -5.8405E+00 | 6.0265E+00 | -3.2228E+00 | 8.4172E-01 | 0 |
| 8 | -2.7786 | -1.5732E+00 | 6.4761E+00 | -1.3283E+01 | 1.5179E+01 | -8.4341E+00 | 1.5699E+00 | 0 |
| 9 | -0.54558 | -3.9675E-01 | 2.475E+00 | -3.7665E+00 | 3.2984E+00 | -1.5429E+00 | 2.9261E-01 | 0 |
| 10 | -5.7957 | 3.2715E-02 | -1.7802E-01 | 1.8732E-01 | -1.2695E-01 | 4.9531E-02 | -9.8246E-03 | 7.7459E-04 |
| 11 | -0.73014 | -1.1791E-01 | -9.5384E-02 | 1.4286E-01 | -9.6041E-02 | 3.4245E-02 | -6.3834E-03 | 4.912E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.00696 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.3 | mm | 0.0824 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.59 | mm | 0.181 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.13 | mm | 0.00904 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
