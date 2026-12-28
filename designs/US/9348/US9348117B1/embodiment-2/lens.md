# Miniature camera lens, 5 elements, 4.16 mm, f/2.21

- lens: US9348117B1/embodiment-2
- source: US9348117B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.21
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.16 mm at f/2.21, with a half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop |
| 2 | 1.567 | 0.501 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.726 | 0.143 | air | asphere |
| 4 | 2.82 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.615 | 0.431 | air | asphere |
| 6 | -171.08 | 0.386 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.12 | 0.446 | air | asphere |
| 8 | -0.805 | 0.377 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.124 | 0.031 | air | asphere |
| 10 | 2.213 | 1.228 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.161 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.406 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.056729 | -1.4173E-03 | 3.4141E-02 | -4.4188E-02 | -1.8227E-02 | 9.6568E-02 | -7.3915E-02 | 0 |
| 3 | -36.858 | -7.9224E-02 | 1.2212E-01 | -8.9107E-02 | -2.0461E-02 | 4.2256E-02 | -2.9081E-02 | 0 |
| 4 | -29.748 | -1.0823E-01 | 1.2402E-01 | 1.3719E-02 | -1.6058E-01 | 9.3924E-02 | 6.5936E-04 | 0 |
| 5 | -7.5419 | 1.6294E-02 | 5.2629E-02 | 1.2888E-01 | -2.3347E-01 | 1.3023E-01 | 8.006E-03 | 0 |
| 6 | -35 | -8.0703E-02 | -2.8333E-02 | 1.5224E-02 | -1.9561E-02 | -3.0105E-03 | 5.1744E-02 | -4.2746E-02 |
| 7 | 1.5855 | -2.5215E-02 | -3.9166E-02 | 1.3165E-02 | 2.758E-02 | -7.9444E-03 | -3.3437E-03 | 0 |
| 8 | -3.6368 | -7.2108E-02 | -1.6445E-02 | 1.2361E-01 | -4.5828E-02 | -6.7087E-03 | 2.7455E-03 | 2.8805E-04 |
| 9 | -0.73284 | 1.0669E-01 | -3.1839E-02 | 2.3781E-02 | 9.6604E-03 | -3.2436E-03 | -2.6915E-03 | 7.7123E-04 |
| 10 | -21.9 | -1.0677E-01 | 6.1991E-02 | -3.3262E-02 | 1.4699E-02 | -3.8116E-03 | 5.068E-04 | -2.7051E-05 |
| 11 | -10.108 | -4.7664E-02 | 1.7942E-02 | -6.8829E-03 | 1.8782E-03 | -3.2921E-04 | 3.3006E-05 | -1.4013E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.4 | mm | 0.0512 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.84 | mm | 0.0467 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.22 | mm | 0.0658 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 23.07 | mm | 0.185 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
