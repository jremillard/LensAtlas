# Telephoto lens, 6 elements, 15.16 mm, f/3.65

- lens: US11262545B2/embodiment-6
- source: US11262545B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.16
- f_number: 3.65
- half_field_deg: 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 15.16 mm at f/3.65, with a half field of 9.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.597 | 2.1 | 1.544 / 56 | element 1, asphere |
| 2 | -86.874 | 0.1 | air | asphere |
| 3 | 8.206 | 0.392 | 1.583 / 30.2 | element 2, asphere |
| 4 | 2.397 | 0.418 | air | asphere |
| 5 | infinity | -0.356 | air | stop |
| 6 | 3.756 | 0.903 | 1.544 / 56 | element 3, asphere |
| 7 | -18.042 | 0.291 | air | asphere |
| 8 | -4.501 | 1.407 | 1.699 / 30.1 | element 4 |
| 9 | 9.697 | 0.159 | air |  |
| 10 | -20.637 | 0.479 | 1.705 / 14 | element 5, asphere |
| 11 | -7.1 | 0.28 | air | asphere |
| 12 | 4.068 | 0.433 | 1.584 / 28.2 | element 6, asphere |
| 13 | 3.961 | 0.64 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 6.478 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.65414 | -1.4849E-05 | -5.8894E-05 | 4.5996E-05 | -9.6495E-06 | 9.6901E-07 | 0 | 0 |
| 2 | 10 | 1.6698E-02 | -2.1221E-03 | 1.0844E-03 | -4.38E-04 | 8.8476E-05 | 0 | 0 |
| 3 | 15.761 | -3.9489E-02 | 1.8676E-02 | -7.5885E-03 | 1.7021E-03 | -1.5341E-04 | 0 | 0 |
| 4 | 0.8288 | -6.6862E-02 | 2.9584E-02 | -1.2755E-02 | 3.3849E-03 | -5.3258E-04 | 0 | 0 |
| 6 | 0 | 8.1352E-03 | 3.5096E-03 | 9.7907E-07 | 2.1214E-04 | -1.3644E-04 | 0 | 0 |
| 7 | 0 | 4.3451E-03 | -7.4659E-03 | 3.0163E-03 | -4.177E-04 | -1.1639E-04 | 0 | 0 |
| 10 | -19.007 | 4.5772E-02 | -5.1548E-02 | 4.0394E-02 | -1.5774E-02 | 2.6918E-03 | -1.055E-04 | 0 |
| 11 | -1 | 4.1364E-02 | -7.1129E-02 | 6.3146E-02 | -2.6426E-02 | 4.6943E-03 | -1.9522E-04 | 0 |
| 12 | -25.201 | -9.5493E-03 | -8.2393E-02 | 6.943E-02 | -2.8339E-02 | 4.3463E-03 | -1.2912E-04 | 3.1442E-05 |
| 13 | -10.855 | -3.9328E-02 | -1.7191E-02 | 1.618E-02 | -3.7919E-03 | -1.8046E-03 | 1.0659E-03 | -1.4776E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.16 | mm | 0.0606 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.4 | mm | 0.0512 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.13 | mm | 0.121 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 515.44 | mm | 4.12 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 524.138): very weak lens (printed 515.44, table gives
  524), printed rounding of radii is too coarse.
