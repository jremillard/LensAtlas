# Miniature camera lens, 4 elements, 4.88 mm, f/3.5

- lens: US8405755B2/embodiment-4
- source: US8405755B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 3.5
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 6 aspheric surfaces. The focal length is 4.88 mm at f/3.5, with a
half field of 31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.52212 | 0.764 | 1.834 / 37.3 | element 1 |
| 2 | 4.41448 | 0.1 | air |  |
| 3 | infinity | 0.173 | air | stop |
| 4 | -4.6406 | 0.4 | 1.633 / 23.4 | element 2, asphere |
| 5 | 4.32311 | 0.204 | air | asphere |
| 6 | 7.26194 | 0.897 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.92505 | 0.1 | air | asphere |
| 8 | 2.88177 | 1.5 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.806 | 0.963 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 1.016 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -3.91311 | -6.49641E-03 | -2.79184E-02 | 7.74638E-02 | 1.86967E-01 | -4.6953E-01 | 0 | 0 |
| 5 | -17.8246 | 1.46572E-02 | 1.91703E-02 | -1.43461E-03 | -9.26915E-03 | 6.9496E-04 | 0 | 0 |
| 6 | -2.90912 | 4.26823E-03 | 2.27272E-03 | 2.42212E-03 | 4.65559E-04 | -1.30246E-03 | 0 | 0 |
| 7 | 0.0691437 | 3.59515E-03 | 4.53563E-03 | -4.31317E-04 | 7.64206E-04 | -2.20064E-04 | 0 | 0 |
| 8 | -1.05269 | -6.13171E-03 | 7.55714E-04 | 3.22042E-04 | -9.22381E-05 | -5.38502E-06 | -2.27961E-06 | 9.55732E-07 |
| 9 | -0.08218 | -4.25289E-03 | -1.23443E-03 | 1.08962E-04 | 3.79074E-05 | -4.86763E-06 | 8.92555E-07 | -6.05662E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.96 | mm | 0.0477 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.48 | mm | 0.0278 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.95 | mm | 0.0316 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.82 | mm | 0.263 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
