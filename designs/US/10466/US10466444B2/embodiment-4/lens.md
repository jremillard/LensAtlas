# Miniature camera lens, 6 elements, 7.48 mm, f/2.25

- lens: US10466444B2/embodiment-4
- source: US10466444B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.25
- half_field_deg: 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 7.48 mm at f/2.25, with a half field of 16.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.82 | air |  |
| 2 | 1.969 | 0.932 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.782 | 0.06 | air | asphere |
| 4 | 3.634 | 0.22 | 1.669 / 19.5 | element 2, asphere |
| 5 | 2.167 | 0.479 | air | asphere |
| 6 | infinity | -0.419 | air | stop |
| 7 | 2.116 | 0.644 | 1.544 / 56 | element 3, asphere |
| 8 | 3.933 | 0.785 | air | asphere |
| 9 | -34.388 | 0.25 | 1.614 / 26 | element 4, asphere |
| 10 | 2.804 | 0.314 | air | asphere |
| 11 | infinity | 1.098 | air |  |
| 12 | -3.426 | 0.765 | 1.669 / 19.5 | element 5, asphere |
| 13 | -1.727 | 0.069 | air | asphere |
| 14 | -1.585 | 0.28 | 1.544 / 56 | element 6, asphere |
| 15 | -3.786 | 0.3 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.507 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12427 | -5.4647E-03 | 3.4159E-03 | -4.459E-03 | 2.3188E-03 | -6.3209E-04 | 0 | 0 |
| 3 | -46.432 | 5.3441E-04 | 5.3474E-02 | -3.8548E-02 | 1.2003E-02 | -1.9942E-03 | 1.6418E-04 | 0 |
| 4 | -64.621 | 5.5397E-02 | 7.0484E-03 | -3.1165E-02 | 2.1184E-02 | -5.6625E-03 | 4.7338E-04 | 0 |
| 5 | -23.406 | 5.3732E-02 | 2.6298E-01 | -5.3884E-01 | 4.6702E-01 | -1.8676E-01 | 2.8101E-02 | 0 |
| 7 | -11.353 | -7.3393E-04 | 4.1752E-01 | -7.3824E-01 | 6.2443E-01 | -2.5638E-01 | 4.0739E-02 | 0 |
| 8 | -2.8393 | -4.1264E-02 | 4.1855E-02 | -6.8437E-02 | 5.7464E-02 | -2.7962E-02 | 5.7185E-03 | 0 |
| 9 | 37.835 | -2.2301E-01 | 5.6495E-04 | 2.609E-01 | -4.6654E-01 | 3.5736E-01 | -1.0633E-01 | 0 |
| 10 | -2.103 | -1.0458E-01 | 3.7938E-02 | 3.267E-01 | -5.7338E-01 | 4.664E-01 | -1.4819E-01 | 0 |
| 12 | -0.37098 | -2.3303E-04 | -3.0097E-02 | 3.4077E-02 | -1.7257E-02 | 4.6605E-03 | -4.7602E-04 | 0 |
| 13 | -0.76908 | 3.6419E-02 | -7.4815E-02 | 5.4062E-02 | -1.9628E-02 | 3.8913E-03 | -2.9399E-04 | 0 |
| 14 | -1.779 | 1.2877E-02 | -3.0177E-02 | 6.8052E-03 | 2.6539E-03 | -1.2386E-03 | 2.7134E-04 | -2.8557E-05 |
| 15 | 0.84077 | -3.135E-02 | 5.7078E-02 | -5.4177E-02 | 2.3888E-02 | -5.4925E-03 | 6.0075E-04 | -1.9846E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.53 | mm | 0.0682 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.48 | mm | 0.0598 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.21 | mm | 0.0337 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.41 | mm | 0.0353 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.25 | mm | 0.042 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
