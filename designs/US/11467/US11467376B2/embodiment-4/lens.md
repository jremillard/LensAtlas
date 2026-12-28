# Telephoto lens, 3 elements, 27.73 mm, f/3.47

- lens: US11467376B2/embodiment-4
- source: US11467376B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.73
- f_number: 3.47
- half_field_deg: 5.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, imaging apparatus and electronic device". It has 3 elements and 6 aspheric surfaces. The
focal length is 27.73 mm at f/3.47, with a half field of 5.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.117 | 2.56 | 1.544 / 56 | element 1, asphere |
| 2 | -44.791 | 0.04 | air | asphere |
| 3 | 26.737 | 0.5 | 1.614 / 26 | element 2, asphere |
| 4 | 9.343 | 1.915 | air | asphere |
| 5 | -3.873 | 1.475 | 1.544 / 56 | element 3, asphere |
| 6 | -4.886 | -1.006 | air | asphere |
| 7 | infinity | 6.006 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 8.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.9604E-05 | 2.6737E-05 | -3.098E-07 | 1.9227E-08 | 0 | 0 | 0 |
| 2 | 0 | -1.1807E-03 | 2.21E-04 | -1.7842E-05 | 4.9498E-07 | 0 | 0 | 0 |
| 3 | 0 | -1.1712E-04 | -2.8308E-04 | 5.8208E-05 | -5.8074E-06 | 2.4026E-07 | -2.4558E-09 | 0 |
| 4 | 0 | 1.0155E-03 | -5.3296E-04 | 8.3258E-05 | -5.2202E-06 | -3.1198E-08 | 1.0772E-08 | 0 |
| 5 | 0 | 1.7034E-03 | -1.6263E-04 | 1.3914E-04 | -2.518E-05 | 2.4279E-06 | -1.18E-07 | 2.3987E-09 |
| 6 | 0 | 1.3345E-03 | -9.0469E-05 | 6.6723E-05 | -1.1337E-05 | 1.0173E-06 | -4.5208E-08 | 7.8583E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.73 | mm | 0.111 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.49 | mm | 0.0919 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.66 | mm | 0.189 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -70.55 | mm | 0.564 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
