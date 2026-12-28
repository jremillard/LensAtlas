# Miniature camera lens, 5 elements, 4.11 mm, f/2.81

- lens: US8339718B1/embodiment-6
- source: US8339718B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.81
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.11 mm at f/2.81, with a
half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.36293 | 0.595 | 1.544 / 55.9 | element 1, asphere |
| 2 | 19.1939 | 0.028 | air | asphere |
| 3 | infinity | 0.096 | air | stop |
| 4 | -3.3327 | 0.264 | 1.64 / 23.3 | element 2, asphere |
| 5 | -9.779 | 0.441 | air | asphere |
| 6 | -3.1601 | 0.264 | 1.634 / 23.8 | element 3, asphere |
| 7 | -8.881 | 0.293 | air | asphere |
| 8 | -4.4248 | 1.039 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.88642 | 0.371 | air | asphere |
| 10 | -1.1628 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | 8.5179 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.529073 | 2.22092E-02 | -4.79115E-03 | 2.60836E-02 | -8.33368E-02 | -3.71644E-02 | -3.3371E-04 | 0 |
| 2 | 3 | -7.98842E-02 | -4.01038E-02 | 4.28402E-02 | -1.22322E-01 | 1.21917E-01 | -3.06454E-02 | 0 |
| 4 | -10 | 1.92498E-02 | 1.43875E-01 | -1.38667E-01 | 2.71316E-01 | -1.12858E-01 | 1.88828E-02 | 0 |
| 5 | -1 | 1.09408E-01 | 1.69076E-01 | -1.19296E-01 | 1.94973E-01 | 5.36682E-02 | 4.54331E-02 | 0 |
| 6 | -1.11903 | -3.677E-01 | 4.69291E-02 | -1.28534E-01 | 2.4202E-02 | -2.88029E-02 | -7.91448E-03 | 0 |
| 7 | -1 | -3.17386E-01 | 1.9522E-01 | -1.17895E-01 | 7.48731E-02 | -4.88303E-03 | -6.46124E-03 | 0 |
| 8 | 1.73354 | -2.03887E-01 | 1.20991E-01 | 1.13854E-02 | -2.60132E-02 | 1.89459E-03 | 1.34799E-03 | 0 |
| 9 | -0.763796 | 1.22556E-01 | -5.001E-02 | 3.73564E-02 | -1.07269E-02 | 1.32791E-03 | 1.41239E-04 | 0 |
| 10 | -2.78565 | 8.29588E-02 | -4.24633E-02 | 8.17172E-03 | -5.81112E-04 | 5.15088E-05 | -3.02971E-06 | -6.85169E-07 |
| 11 | -1 | -1.42881E-02 | -5.72857E-03 | 1.15569E-03 | -4.38947E-05 | -1.52056E-05 | -2.18617E-08 | 2.66285E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.03 | mm | 0.0642 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.88 | mm | 0.063 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.85 | mm | 0.0148 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
