# Miniature camera lens, 6 elements, 3.47 mm, f/1.42

- lens: US9435983B2/embodiment-2
- source: US9435983B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 1.42
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.47 mm at f/1.42, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.374 | air | stop |
| 2 | 2.07 | 0.685 | 1.544 / 55.9 | element 1, asphere |
| 3 | -68.863 | 0.07 | air | asphere |
| 4 | 2.766 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.626 | 0.314 | air | asphere |
| 6 | 5.802 | 0.559 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.584 | 0.306 | air | asphere |
| 8 | -1.748 | 0.236 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.356 | 0.052 | air | asphere |
| 10 | 4.295 | 1.044 | 1.544 / 55.9 | element 5, asphere |
| 11 | -6.443 | 0.269 | air | asphere |
| 12 | 1.183 | 0.268 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.71 | 0.45 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.117 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.035005 | 1.4791E-03 | -1.8918E-02 | 5.1192E-02 | -6.759E-02 | 4.5033E-02 | -1.2495E-02 | 0 |
| 3 | 90 | -1.0843E-01 | 3.4609E-01 | -4.8786E-01 | 3.7995E-01 | -1.6223E-01 | 2.7741E-02 | 0 |
| 4 | -39.254 | -1.6103E-01 | 4.1878E-01 | -5.3253E-01 | 3.6906E-01 | -1.5065E-01 | 2.8162E-02 | 0 |
| 5 | -15.159 | 8.7774E-02 | -2.4368E-01 | 5.1365E-01 | -5.7649E-01 | 3.0845E-01 | -6.1447E-02 | 5.9819E-07 |
| 6 | -43.861 | -4.4301E-02 | -2.9701E-02 | 3.6391E-02 | -3.7884E-02 | 3.8097E-02 | -1.0543E-02 | 0 |
| 7 | 17.941 | -1.3329E-01 | 1.3335E-01 | -1.262E-01 | -1.1038E-01 | 3.1886E-01 | -2.026E-01 | 4.1293E-02 |
| 8 | -0.11722 | -5.2943E-02 | 2.5223E-01 | -4.085E-01 | 3.981E-01 | -1.7521E-01 | 2.762E-02 | 1.6667E-06 |
| 9 | -6.6142 | -1.4201E-01 | 2.5904E-01 | -3.0724E-01 | 2.1911E-01 | -7.9275E-02 | 1.188E-02 | -1.0252E-04 |
| 10 | 1.3599 | -5.4346E-02 | 4.0917E-02 | -7.3444E-02 | 5.169E-02 | -1.869E-02 | 2.6405E-03 | 0 |
| 11 | -86.708 | -1.5355E-02 | 1.8405E-02 | -2.5171E-02 | 1.0534E-02 | -1.8652E-03 | 1.1725E-04 | 0 |
| 12 | -7.2246 | -3.834E-01 | 1.8322E-01 | -5.8503E-02 | 1.3756E-02 | -2.2384E-03 | 2.3262E-04 | -1.1908E-05 |
| 13 | -3.5041 | -2.3343E-01 | 1.5952E-01 | -7.5133E-02 | 2.277E-02 | -4.1841E-03 | 4.1466E-04 | -1.6812E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.32 | mm | 0.0986 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
