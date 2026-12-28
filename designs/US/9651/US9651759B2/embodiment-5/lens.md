# Miniature camera lens, 6 elements, 3.16 mm, f/2.7

- lens: US9651759B2/embodiment-5
- source: US9651759B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.7
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.16 mm at f/2.7, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100.884 | 0.2 | 1.535 / 55.7 | element 1, asphere |
| 2 | 24.236 | 0.1 | air | asphere |
| 3 | infinity | 0.229 | air | stop |
| 4 | 1.882 | 0.619 | 1.535 / 55.7 | element 2, asphere |
| 5 | -3.393 | 0.1 | air | asphere |
| 6 | 26.136 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.457 | 0.512 | air | asphere |
| 8 | -6.103 | 0.536 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.923 | 0.155 | air | asphere |
| 10 | -0.866 | 0.235 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.066 | 0.11 | air | asphere |
| 12 | 1.148 | 0.692 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.858 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | -1.5513E-01 | -5.69E-02 | 2.0437E-01 | -1.5315E-01 | -9.1905E-02 | 9.7885E-02 | 0 |
| 2 | 8.5588 | -2.2916E-01 | 3.4895E-03 | 1.9964E-01 | -2.1253E-01 | 0 | 0 | 0 |
| 4 | -1.0142 | -4.7366E-02 | -6.1099E-02 | 6.9461E-02 | -4.9738E-02 | 0 | 0 | 0 |
| 5 | -44.458 | -9.3977E-02 | 1.0375E-01 | -9.4067E-02 | -2.9284E-02 | 5.7991E-02 | -2.3946E-02 | 0 |
| 6 | -79.287 | -1.3623E-01 | 1.8896E-01 | 1.0595E-02 | -1.2634E-01 | 6.0854E-02 | -7.334E-03 | 0 |
| 7 | -20.107 | -2.0534E-02 | -1.2491E-03 | 1.5135E-01 | -1.9012E-01 | 1.0356E-01 | -2.4709E-02 | 0 |
| 8 | -16.34 | -6.2213E-02 | 4.3882E-03 | -4.8351E-02 | -1.9409E-02 | 6.968E-03 | 6.9703E-02 | -3.4312E-02 |
| 9 | 0.90865 | -7.4445E-02 | -7.7559E-03 | 1.8166E-02 | 2.8734E-02 | -6.3193E-03 | -1.7508E-03 | 0 |
| 10 | -4.626 | -1.6384E-01 | -2.8094E-02 | 1.5037E-01 | -4.6361E-02 | -1.2751E-02 | 2.4978E-03 | 8.893E-04 |
| 11 | -0.54072 | 1.656E-01 | -2.4007E-02 | 3.7319E-03 | 9.1089E-03 | -8.4586E-04 | -1.7215E-03 | 8.0427E-04 |
| 12 | -8.6276 | -9.5989E-02 | 4.7671E-02 | -3.9926E-02 | 2.1114E-02 | -5.9157E-03 | 8.5235E-04 | -5.0303E-05 |
| 13 | -3.9123 | -5.9718E-02 | 2.3256E-02 | -8.7862E-03 | 2.209E-03 | -3.5658E-04 | 3.3239E-05 | -1.3518E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -36.51 | mm | 0.292 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.02 | mm | 0.0402 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.28 | mm | 0.106 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -37.9 | mm | 0.303 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
