# Miniature camera lens, 5 elements, 2.77 mm, f/2.6

- lens: USRE46747E/embodiment-5
- source: USRE46747E
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2.6
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.77 mm at f/2.6, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.02752 | 0.422 | 1.544 / 55.9 | element 1, asphere |
| 2 | 11.9204 | 0.007 | air | asphere |
| 3 | infinity | 0.067 | air | stop |
| 4 | -27.933 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.7131 | 0.146 | air | asphere |
| 6 | 3.0151 | 0.264 | 1.544 / 55.9 | element 3, asphere |
| 7 | 9.771 | 0.326 | air | asphere |
| 8 | -1.3679 | 0.303 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.73363 | 0.062 | air | asphere |
| 10 | 1.35922 | 0.623 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.92894 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.516 / 64.1 |  |
| 13 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.343318 | -3.36501E-02 | 2.50508E-02 | -8.11433E-01 | 7.34044E-01 | -2.11137E+00 | 6.5942E-01 | 0 |
| 2 | -384.768 | -3.92263E-01 | 7.1473E-01 | -1.10836E+00 | 1.56618E-01 | -4.24482E-01 | -1.61826E-01 | 0 |
| 4 | 0 | -3.52197E-01 | 2.11016E+00 | -2.30435E+00 | 6.30659E-01 | -4.21843E-01 | 2.70839E-01 | 0 |
| 5 | -5.47436 | -1.60611E-01 | 1.97313E+00 | -1.90023E+00 | 1.77306E+00 | -1.72994E-01 | 1.9208E-01 | 0 |
| 6 | -26.9833 | -3.70184E-01 | 5.45888E-03 | 1.28146E+00 | -1.48368E+00 | -3.03682E+00 | 5.86777E+00 | -3.70015E+00 |
| 7 | -30 | -1.70307E-01 | -4.48634E-01 | 1.00739E+00 | -1.30601E-01 | -8.70973E-02 | -6.63675E-01 | 0 |
| 8 | -18.2327 | 1.2611E-01 | -1.41052E+00 | 1.88321E+00 | -1.09476E+00 | 2.38898E-01 | -2.35952E-02 | 1.00283E-01 |
| 9 | 0.271553 | 2.38866E-01 | -4.98677E-01 | 1.32517E-01 | 3.93077E-01 | -9.29186E-02 | -3.18795E-01 | 1.66194E-01 |
| 10 | -23.3863 | -3.52152E-01 | 1.87769E-01 | -5.29516E-02 | 9.35449E-03 | 4.99858E-03 | -3.13159E-03 | 4.3156E-04 |
| 11 | -8.4477 | -1.46856E-01 | 7.7538E-02 | -3.6297E-02 | 1.01599E-02 | -2.20638E-03 | 2.80074E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.9 | mm | 0.0632 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.98 | mm | 0.12 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.88 | mm | 0.087 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -11.0117): printed -10.88, the table gives -11.01 for
  this weak element (about 1%, rounding).
