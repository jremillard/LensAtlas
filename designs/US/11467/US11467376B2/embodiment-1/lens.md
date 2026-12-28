# Telephoto lens, 3 elements, 29.02 mm, f/3.63

- lens: US11467376B2/embodiment-1
- source: US11467376B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.02
- f_number: 3.63
- half_field_deg: 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, imaging apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The
focal length is 29.02 mm at f/3.63, with a half field of 4.9 degrees.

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
- Half field: 4.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.223 | 2.656 | 1.853 / 39 | element 1, asphere |
| 2 | -99.144 | 0.052 | air | asphere |
| 3 | infinity | 0.7 | 1.785 / 26.1 | element 2 |
| 4 | 7.703 | 1.594 | air |  |
| 5 | -7.552 | 0.8 | 1.544 / 56 | element 3, asphere |
| 6 | -7.019 | -0.731 | air | asphere |
| 7 | infinity | 5.731 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 8.821 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.551E-05 | 7.1576E-06 | -2.455E-07 | -9.365E-09 | 0 | 0 | 0 |
| 2 | 0 | -1.378E-04 | 4.8443E-05 | -4.3983E-06 | 1.0842E-07 | 0 | 0 | 0 |
| 5 | 0 | -1.4503E-03 | 2.9848E-04 | -2.5255E-05 | -2.9913E-07 | 2.0226E-07 | -1.1263E-08 | 2.364E-10 |
| 6 | 0 | -7.2452E-04 | 1.8693E-04 | -1.0972E-05 | -1.0198E-06 | 2.2631E-07 | -1.3224E-08 | 3.0033E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.02 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.01 | mm | 0.0721 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.82 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 119.55 | mm | 0.956 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
