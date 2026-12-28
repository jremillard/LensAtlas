# Miniature camera lens, 5 elements, 3.56 mm, f/2.4

- lens: US9201217B2/embodiment-10
- source: US9201217B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.4
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.56 mm at f/2.4, with a half field
of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.4475 | 0.48 | 1.546 / 55.9 | element 1, asphere |
| 3 | 7 | 0.137 | air | asphere |
| 4 | 16.9199 | 0.28 | 1.633 / 23.6 | element 2, asphere |
| 5 | 2.5799 | 0.18 | air | asphere |
| 6 | 8.5806 | 0.42 | 1.546 / 55.9 | element 3, asphere |
| 7 | -5.9082 | 0.46 | air | asphere |
| 8 | -4.7184 | 0.76 | 1.546 / 55.9 | element 4, asphere |
| 9 | -0.7928 | 0.38 | air | asphere |
| 10 | -0.5002 | 0.59 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.8828 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64 |  |
| 13 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0464 | 1.369E-02 | 3.2708E-02 | -1.0823E-02 | 1.118E-01 | -1.678E-01 | 1.0229E-01 | 0 |
| 3 | 36.4037 | -5.5337E-02 | 1.9968E-01 | -4.3491E-01 | 5.4294E-01 | -3.2304E-01 | -4.3017E-01 | 0 |
| 4 | -64.2821 | -1.8439E-01 | 4.0673E-01 | -6.9615E-01 | 4.4013E-01 | -2.3518E-01 | -4.3963E-01 | 0 |
| 5 | -31.432 | 1.9262E-02 | 1.1964E-01 | -2.0469E-01 | 4.577E-01 | -7.7414E-01 | 3.6947E-01 | 0 |
| 6 | 4.6332 | -2.3439E-01 | 1.2647E-01 | 8.9268E-02 | -8.7845E-01 | 2.1237E+00 | -1.5074E+00 | 0 |
| 7 | -90 | -2.3636E-01 | 1.3871E-01 | -1.1833E-01 | -9.5347E-02 | 2.9499E-01 | -1.041E-01 | 0 |
| 8 | 0.9863 | -2.3214E-01 | 1.4357E-01 | 2.4713E-02 | 5.1261E-02 | -3.4915E-01 | 3.3304E-01 | -1.027709E-01 |
| 9 | -2.6785 | -1.6086E-01 | 1.6605E-01 | -1.6808E-02 | -2.889E-02 | -5.381E-03 | 6.7406E-03 | -8.6287E-04 |
| 10 | -2.5528 | 2.3856E-01 | -7.5314E-02 | -1.225E-01 | 1.0596E-01 | -3.43E-03 | -2.8679E-02 | 1.2149E-02 |
| 11 | -26.0468 | 2.207E-01 | -1.6735E-01 | 5.8151E-02 | -9.6868E-03 | 2.3421E-04 | 1.5798E-04 | -2.1537E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -1.5369E-03 |
| 11 | 9.07E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.232 | mm | 0.0259 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.7855 | mm | 0.0383 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.4524 | mm | 0.0516 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.6274 | mm | 0.013 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.4871 | mm | 0.0119 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.8456): printed fe2 does not follow from the printed
  radii and index 1.633 (table gives -4.846; an index near 1.641 would fit).
