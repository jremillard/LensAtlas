# Miniature camera lens, 5 elements, 4.71 mm, f/2.45

- lens: US8305697B1/embodiment-1
- source: US8305697B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.71
- f_number: 2.45
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.71 mm at f/2.45, with a
half field of 30.8 degrees.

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
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.53739 | 0.797 | 1.544 / 55.9 | element 1, asphere |
| 2 | -16.6377 | -0.012 | air | asphere |
| 3 | infinity | 0.062 | air | stop |
| 4 | -25 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.3291 | 0.483 | air | asphere |
| 6 | -2.61924 | 0.556 | 1.634 / 23.8 | element 3, asphere |
| 7 | -4.4534 | 0.206 | air | asphere |
| 8 | -1.91 | 0.671 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.88277 | 0.336 | air | asphere |
| 10 | -3.4649 | 0.38 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.18648 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.729 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.92801 | 2.02214E-01 | -1.35253E-01 | 1.15076E-01 | -6.87204E-02 | 3.14053E-02 | -1.44736E-02 |
| 2 | -50 | -3.65441E-04 | 6.10674E-02 | -1.57861E-01 | 1.72636E-01 | -1.35006E-01 | 5.45873E-02 |
| 4 | -0.0000000000000204669 | -9.90794E-03 | 4.35845E-02 | 1.16899E-01 | -4.16461E-01 | 4.86323E-01 | -1.73762E-01 |
| 5 | -19.8838 | 5.94172E-03 | -2.16465E-02 | 2.41431E-01 | -4.81951E-01 | 4.20328E-01 | -6.09037E-02 |
| 6 | -1.24756 | -1.75802E-01 | -7.84503E-02 | 8.54835E-02 | -7.26035E-02 | 7.17985E-02 | 0 |
| 7 | -0.349183 | -8.95352E-02 | -1.94835E-03 | 6.44587E-02 | -6.28067E-02 | 3.22769E-02 | 0 |
| 8 | 0.627301 | -1.63293E-02 | 1.97902E-01 | -1.74082E-01 | 1.20971E-01 | -7.12512E-02 | 2.04461E-02 |
| 9 | -2.98637 | -1.01288E-01 | 1.55767E-01 | -7.36168E-02 | 2.66609E-02 | -1.02812E-02 | 1.86022E-03 |
| 10 | -50 | 3.88577E-02 | -3.60052E-02 | 1.15951E-02 | -9.2485E-04 | -1.89115E-04 | 2.79382E-05 |
| 11 | -18.1191 | -4.35612E-02 | 1.17905E-02 | -4.53343E-03 | 1.04319E-03 | -1.13806E-04 | 4.15334E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.71 | mm | 0.0188 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.37 | mm | 0.091 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.47 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
