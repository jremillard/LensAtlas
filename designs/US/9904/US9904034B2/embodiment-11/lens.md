# Miniature camera lens, 4 elements, 2.54 mm, f/2.45

- lens: US9904034B2/embodiment-11
- source: US9904034B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 2.45
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.54 mm at f/2.45, with a half field of 41.8 degrees.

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
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.126 | air | stop |
| 2 | 1.065 | 0.364 | 1.544 / 56 | element 1, asphere |
| 3 | 4.028 | 0.301 | air | asphere |
| 4 | -1.565 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | -2.17 | 0.231 | air | asphere |
| 6 | -1.94 | 0.386 | 1.544 / 56 | element 3, asphere |
| 7 | -0.851 | 0.29 | air | asphere |
| 8 | 1.695 | 0.3 | 1.544 / 56 | element 4, asphere |
| 9 | 0.679 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73204 | 7.9641E-02 | -4.1794E-01 | 2.1803E+00 | -6.0951E+00 | 0 | 0 | 0 |
| 3 | -90 | 3.5831E-02 | -1.2963E+00 | 2.1422E+00 | -6.0305E+00 | 0 | 0 | 0 |
| 4 | 4.687 | -4.2757E-01 | 6.3181E-01 | -8.4214E+00 | 4.2149E+01 | -4.7083E+01 | 0 | 0 |
| 5 | -3.2001 | -9.9887E-02 | -1.0877E+00 | 4.8641E+00 | -1.5288E+01 | 4.3836E+01 | -3.9915E+01 | 0 |
| 6 | 0.033037 | 7.5766E-01 | -8.0202E-01 | -1.191E+00 | 3.5038E+00 | -2.8883E+00 | 8.1147E-01 | 0 |
| 7 | -5.1133 | -3.9575E-02 | 1.6463E+00 | -4.3953E+00 | 5.4422E+00 | -3.5618E+00 | 1.1882E+00 | -1.5984E-01 |
| 8 | -27.117 | -6.1119E-02 | -1.8367E-01 | 2.2954E-01 | -1.1303E-01 | 2.8672E-02 | -3.6913E-03 | 1.8876E-04 |
| 9 | -4.9853 | -1.7429E-01 | 9.7125E-02 | -5.4327E-02 | 2.2721E-02 | -5.7459E-03 | 7.4487E-04 | -3.6595E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.95 | mm | 0.0796 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
