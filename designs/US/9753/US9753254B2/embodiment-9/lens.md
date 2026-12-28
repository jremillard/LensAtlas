# Miniature camera lens, 4 elements, 6.86 mm, f/2.8

- lens: US9753254B2/embodiment-9
- source: US9753254B2
- example: Embodiment 9, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.86
- f_number: 2.8
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 6.86 mm at f/2.8, with a half field of 17 degrees.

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
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.495 | air | stop |
| 2 | 1.817 | 0.636 | 1.535 / 55.7 | element 1, asphere |
| 3 | 11.899 | 0.197 | air | asphere |
| 4 | -1.85 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.767 | 1.398 | air | asphere |
| 6 | 13.581 | 0.928 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.597 | 0.702 | air | asphere |
| 8 | -13.13 | 0.25 | 1.535 / 55.7 | element 4, asphere |
| 9 | 2.066 | 1 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 1.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1445 | 3.4257E-02 | 3.9829E-03 | -2.3829E-04 | 6.5293E-04 | 4.8127E-04 | 0 |
| 3 | 88.889 | 6.4341E-02 | -1.971E-02 | -1.0935E-03 | 1.3661E-03 | -2.3479E-03 | 0 |
| 4 | -3.7046 | 3.6507E-01 | -3.581E-01 | 2.733E-01 | -1.3129E-01 | 2.7048E-02 | 0 |
| 5 | -4.6943 | 3.5967E-01 | -2.6614E-01 | 1.7221E-01 | -4.6855E-02 | -1.2068E-02 | 1.1066E-02 |
| 6 | 60.996 | 3.2129E-02 | -3.1074E-02 | 1.147E-02 | -5.3691E-03 | 1.5994E-03 | -1.6732E-04 |
| 7 | -10.292 | -3.6148E-02 | -1.8569E-03 | -5.8362E-03 | 3.14E-03 | -4.6275E-04 | -2.3006E-06 |
| 8 | 80.887 | -1.7238E-01 | 3.6846E-02 | 3.7379E-03 | -1.778E-03 | 7.3595E-04 | 7.8475E-06 |
| 9 | -8.301 | -9.5638E-02 | 4.0776E-02 | -1.5789E-03 | -2.6279E-03 | 3.0328E-04 | 9.36E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.86 | mm | 0.0274 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.92 | mm | 0.0314 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.98 | mm | 0.0478 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.16 | mm | 0.0333 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
