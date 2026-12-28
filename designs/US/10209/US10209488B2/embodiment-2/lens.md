# Wide-angle lens, 5 elements, 2.06 mm, f/2.15

- lens: US10209488B2/embodiment-2
- source: US10209488B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.15
- half_field_deg: 54.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.06 mm at f/2.15, with a half field of 54.5 degrees.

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
- Half field: 54.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.763 | 0.25 | 1.523 / 52.3 | element 1, asphere |
| 2 | -3.459 | 0.774 | air | asphere |
| 3 | infinity | 0.045 | air | stop |
| 4 | -196.078 | 0.827 | 1.544 / 56 | element 2, asphere |
| 5 | -1.089 | 0.035 | air | asphere |
| 6 | 1.873 | 0.2 | 1.671 / 19.5 | element 3, asphere |
| 7 | 1.163 | 0.481 | air | asphere |
| 8 | -3.537 | 0.945 | 1.523 / 52.3 | element 4, asphere |
| 9 | -0.964 | 0.232 | air | asphere |
| 10 | 2.472 | 0.549 | 1.671 / 19.5 | element 5, asphere |
| 11 | 0.851 | 0.5 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.056 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3517 | 2.888E-01 | -2.4258E-01 | 2.0669E-01 | -1.1755E-01 | 3.9922E-02 | -5.7489E-03 | 0 |
| 2 | 6.0888 | 3.6984E-01 | -3.5596E-01 | 5.0688E-01 | -4.878E-01 | 2.8857E-01 | -6.8152E-02 | 0 |
| 4 | 90 | -7.5996E-02 | -5.0373E-01 | 2.9948E+00 | -1.1476E+01 | 1.5245E+01 | 0 | 0 |
| 5 | -1.0066 | 7.7279E-02 | -5.2128E-01 | 1.4049E+00 | -2.2675E+00 | 1.2245E+00 | 0 | 0 |
| 6 | 1.044 | -3.2864E-01 | 1.5083E-01 | 2.6908E-01 | -7.3781E-01 | 5.7993E-01 | -1.5309E-01 | 0 |
| 7 | -1.546 | -3.6925E-01 | 4.7203E-01 | -3.7995E-01 | 1.3577E-01 | -1.8141E-03 | -6.7134E-03 | 0 |
| 8 | -3.7223 | 1.0651E-01 | -1.5449E-01 | 2.6064E-01 | -1.9296E-01 | 6.636E-02 | -8.4822E-03 | -1.7891E-04 |
| 9 | -1.3498 | 2.912E-02 | 5.5096E-02 | -1.647E-01 | 2.0131E-01 | -9.8933E-02 | 2.1557E-02 | -1.7652E-03 |
| 10 | -61.709 | -1.0197E-01 | -5.8935E-02 | 1.0248E-01 | -5.7757E-02 | 1.6512E-02 | -2.3623E-03 | 1.3309E-04 |
| 11 | -5.1855 | -8.02E-02 | 3.0199E-02 | -6.0165E-03 | 4.1242E-04 | 4.6884E-05 | -9.3638E-06 | 4.1012E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.92 | mm | 0.239 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.15 | mm | 0.0412 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
