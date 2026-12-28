# Miniature camera lens, 5 elements, 8.65 mm, f/2.35

- lens: US10802251B2/embodiment-12
- source: US10802251B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.65
- f_number: 2.35
- half_field_deg: 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 8.65 mm at f/2.35, with a half field of 17.3 degrees.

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
- Half field: 17.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.546 | 2 | 1.545 / 56 | element 1, asphere |
| 2 | -4.119 | -0.217 | air | asphere |
| 3 | infinity | 0.321 | air | stop |
| 4 | -3.078 | 1.304 | 1.614 / 26 | element 2, asphere |
| 5 | 8.274 | 0.05 | air | asphere |
| 6 | 2.831 | 1.22 | 1.671 / 19.5 | element 3, asphere |
| 7 | 3.373 | 0.795 | air | asphere |
| 8 | 6.595 | 0.6 | 1.66 / 20.4 | element 4, asphere |
| 9 | 18.218 | 0.604 | air | asphere |
| 10 | -12.691 | 0.439 | 1.634 / 23.8 | element 5, asphere |
| 11 | 14.927 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.21435 | -3.162E-03 | -1.6711E-03 | 1.2859E-03 | -6.3397E-04 | 1.2955E-04 | -9.8548E-06 | 0 |
| 2 | -0.99258 | 2.033E-02 | -8.0036E-03 | 2.6706E-03 | -1.4268E-03 | 5.2589E-04 | -6.9911E-05 | 0 |
| 4 | -1.8512 | 5.5993E-02 | -2.3826E-02 | 8.0186E-03 | -2.4872E-03 | 6.9936E-04 | -9.2935E-05 | 0 |
| 5 | -3.3208 | 4.699E-02 | -5.6126E-02 | 2.6919E-02 | -4.4362E-03 | -5.2903E-04 | 1.4308E-04 | 0 |
| 6 | -1.3741 | -4.0028E-04 | -3.7453E-02 | 2.0918E-02 | -3.7374E-03 | -1.2608E-05 | -3.5911E-06 | 0 |
| 7 | 1.7819 | -3.7499E-02 | -1.3682E-03 | -1.0954E-03 | 3.5321E-03 | -1.0495E-03 | 8.0461E-05 | 0 |
| 8 | -4.5257 | 8.4649E-03 | -2.4388E-02 | 1.0248E-02 | -7.6217E-03 | 4.2102E-03 | -1.0016E-03 | 8.3161E-05 |
| 9 | 49.584 | 2.9945E-02 | -2.5098E-02 | 9.0214E-03 | -5.1686E-03 | 2.2952E-03 | -5.4276E-04 | 5.0826E-05 |
| 10 | -28.068 | -5.4627E-02 | 8.8744E-03 | -6.2E-03 | 6.9647E-03 | -4.0585E-03 | 9.8782E-04 | -8.1093E-05 |
| 11 | 48.207 | -6.594E-02 | 1.6331E-02 | -6.6149E-03 | 3.2397E-03 | -1.2014E-03 | 2.3756E-04 | -1.7884E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.65 | mm | 0.0346 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.5 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.8 | mm | 0.11 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.35 | mm | 0.123 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.75 | mm | 0.086 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
