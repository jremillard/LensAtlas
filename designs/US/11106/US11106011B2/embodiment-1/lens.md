# Miniature camera lens, 7 elements, 5.88 mm, f/1.95

- lens: US11106011B2/embodiment-1
- source: US11106011B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.88
- f_number: 1.95
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.88 mm at f/1.95, with a half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.116 | 1.258 | 1.545 / 56 | element 1, asphere |
| 2 | -6.411 | 0.04 | air | asphere |
| 3 | -3.297 | 0.2 | 1.669 / 19.4 | element 2, asphere |
| 4 | -7.68 | 0.055 | air | asphere |
| 5 | 3.223 | 0.226 | 1.563 / 42.5 | element 3, asphere |
| 6 | 2.067 | 0.266 | air | asphere |
| 7 | infinity | 0.144 | air | stop |
| 8 | 5.33 | 0.38 | 1.669 / 19.4 | element 4, asphere |
| 9 | 9.799 | 0.956 | air | asphere |
| 10 | -33.915 | 0.22 | 1.669 / 19.4 | element 5, asphere |
| 11 | 8.808 | 0.087 | air | asphere |
| 12 | -16.181 | 0.582 | 1.534 / 55.9 | element 6, asphere |
| 13 | 9.24 | 0.05 | air | asphere |
| 14 | 4.818 | 0.597 | 1.68 / 18.4 | element 7, asphere |
| 15 | 5.76 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.731 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3322 | 1.1587E-02 | -1.7108E-04 | 7.9764E-04 | -2.2264E-04 | -2.6605E-05 | 0 | 0 |
| 2 | 8.2505 | 8.374E-02 | -5.28E-02 | 1.9688E-02 | -3.77E-03 | 2.884E-04 | 0 | 0 |
| 3 | -25.475 | 2.3322E-01 | -2.0542E-01 | 9.617E-02 | -2.2292E-02 | 2.0824E-03 | 0 | 0 |
| 4 | 7.9316 | 3.6417E-01 | -2.3011E-01 | 2.6016E-02 | 4.156E-02 | -1.2528E-02 | 0 | 0 |
| 5 | -90 | 1.6697E-01 | -4.932E-02 | -8.5532E-02 | 7.537E-02 | -1.4796E-02 | -9.6149E-04 | 0 |
| 6 | -22.635 | 6.8438E-02 | 1.1605E-03 | -5.854E-02 | 4.0508E-02 | -8.1995E-03 | 0 | 0 |
| 8 | 7.9166 | 5.4059E-03 | -2.5898E-03 | -2.5532E-03 | -1.744E-03 | 4.9946E-04 | 0 | 0 |
| 9 | 3.2612 | -2.5884E-03 | -6.4784E-03 | -6.4586E-03 | -6.6881E-04 | 2.1534E-04 | 0 | 0 |
| 10 | 85.259 | -1.7281E-01 | 7.4063E-02 | -1.4907E-01 | 1.3774E-01 | -1.0192E-01 | 1.702E-02 | 9.2052E-03 |
| 11 | -2.926 | -2.6921E-01 | 2.6152E-01 | -2.7417E-01 | 2.3304E-01 | -1.4168E-01 | 4.9339E-02 | -6.7712E-03 |
| 12 | 76.74 | -1.653E-01 | 1.4175E-01 | -6.4203E-02 | 2.4311E-02 | -1.1257E-02 | 2.4175E-03 | 0 |
| 13 | -90 | -6.2189E-02 | 2.7638E-02 | -1.4924E-02 | 3.6771E-03 | -1.3696E-04 | -6.9779E-05 | 0 |
| 14 | -40.431 | -8.7083E-02 | 2.0867E-02 | 8.9309E-03 | -9.8857E-03 | 3.8647E-03 | -7.1648E-04 | 5.0679E-05 |
| 15 | 4.9279 | -9.7139E-02 | 3.0236E-02 | -9.0891E-03 | 2.6891E-03 | -6.3853E-04 | 9.1143E-05 | -5.8225E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.88 | mm | 0.0235 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.8 | mm | 0.0704 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.02 | mm | 0.0882 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.89 | mm | 0.135 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.43 | mm | 0.0834 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.93 | mm | 0.0874 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 34.47 | mm | 0.276 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
