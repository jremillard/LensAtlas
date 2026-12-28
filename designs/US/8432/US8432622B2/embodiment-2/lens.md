# Wide-angle lens, 4 elements, 1.6 mm, f/2

- lens: US8432622B2/embodiment-2
- source: US8432622B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- f_number: 2
- half_field_deg: 53.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.6 mm at f/2, with a half field of 53.4
degrees.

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
- Half field: 53.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.4088 | 0.81 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.62653 | 3.001 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -88.4956 | 1.759 | 1.535 / 56.3 | element 2, asphere |
| 5 | -0.71911 | 0.245 | air | asphere |
| 6 | -1.28593 | 0.5 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2 | 0.25 | air | asphere |
| 8 | 3.6781 | 1.955 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.40676 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.797 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 9.34284E-03 | -3.02372E-04 | -9.5849E-06 | 5.27934E-07 |
| 2 | -0.323781 | 1.13114E-02 | 2.24676E-03 | 1.37541E-03 | -3.27401E-04 |
| 4 | -1 | -1.08142E-01 | 1.32154E-01 | -4.03721E-01 | 3.89123E-01 |
| 5 | -2.76318 | -9.85588E-02 | 4.12297E-02 | -2.88901E-02 | 8.25254E-03 |
| 6 | -9.93925 | -3.39251E-02 | 7.61049E-03 | 6.44023E-03 | -1.55617E-03 |
| 7 | -10.9143 | -9.94384E-03 | 2.55485E-03 | -6.49253E-04 | 3.61939E-05 |
| 8 | -2.99545 | -1.15893E-03 | 1.32106E-04 | 2.02523E-04 | -5.19147E-06 |
| 9 | -1.42583 | 1.31477E-02 | -2.80051E-03 | 9.9425E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.35 | mm | 0.0108 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.17 | mm | 0.00936 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
