# Miniature camera lens, 4 elements, 4.26 mm, f/2.1

- lens: US8503112B2/embodiment-2
- source: US8503112B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.1
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.26 mm at f/2.1, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1625 | 0.782 | 1.53 / 55.8 | element 1, asphere |
| 2 | -27.7778 | 0.05 | air | asphere |
| 3 | infinity | 0.849 | air | stop |
| 4 | -22.7316 | 0.3 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.6178 | 0.141 | air | asphere |
| 6 | -19.9217 | 2.756 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.33124 | 0.07 | air | asphere |
| 8 | 1.78609 | 0.661 | 1.65 / 21.4 | element 4, asphere |
| 9 | 0.91431 | 1.4 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.12391E-03 | -8.33553E-04 | -3.78405E-03 | 1.27356E-03 | -5.4389E-04 | 0 | 0 |
| 2 | -1 | -1.41991E-02 | -9.90083E-03 | 2.04421E-03 | -1.92668E-03 | 3.6676E-04 | 0 | 0 |
| 4 | 31.108 | -1.10414E-01 | 4.10304E-02 | -4.14555E-02 | 1.49994E-02 | -3.48922E-03 | 0 | 0 |
| 5 | -1 | -5.10673E-02 | 1.22074E-02 | -4.01018E-03 | 5.16063E-04 | 4.24312E-05 | 0 | 0 |
| 6 | -63.4039 | 4.33984E-02 | -4.70396E-02 | 3.25884E-02 | -1.50042E-02 | 4.23364E-03 | -6.44911E-04 | 4.0568E-05 |
| 7 | -2.78356 | -2.79889E-02 | 1.35335E-03 | 1.39017E-04 | -1.03406E-04 | 8.86911E-06 | 5.70628E-07 | 0 |
| 8 | -3.87974 | -1.2241E-02 | -3.36194E-04 | 2.69742E-04 | -1.53391E-05 | -8.36237E-06 | 1.63455E-06 | -9.20451E-08 |
| 9 | -2.75964 | -1.62446E-02 | 1.45319E-03 | 1.26345E-04 | -8.65122E-05 | 1.40078E-05 | -1.0168E-06 | 2.77644E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.89 | mm | 0.0551 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.08 | mm | 0.0566 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
