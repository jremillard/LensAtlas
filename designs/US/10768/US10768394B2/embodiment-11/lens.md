# Infrared lens, 4 elements, 1.81 mm, f/2.65

- lens: US10768394B2/embodiment-11
- source: US10768394B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.81
- f_number: 2.65
- half_field_deg: 37.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.81 mm at f/2.65, with a half field of 37.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.086 | air | stop |
| 2 | -0.594 | 0.162 | 1.536 / 56.1 | element 1, asphere |
| 3 | -0.679 | 0.01 | air | asphere |
| 4 | 1.068 | 0.386 | 1.535 / 56 | element 2, asphere |
| 5 | 1.395 | 0.252 | air | asphere |
| 6 | 1.515 | 0.709 | 1.507 / 56.4 | element 3, asphere |
| 7 | -0.865 | 0.381 | air | asphere |
| 8 | -0.335 | 0.401 | 1.641 / 19.5 | element 4, asphere |
| 9 | -0.543 | 0.2 | air | asphere |
| 10 | infinity | 0.145 | 1.508 / 64.2 |  |
| 11 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1775 | 1.8666E+00 | -1.0941E+01 | 6.5651E+01 | -1.689E+02 | 0 | 0 | 0 |
| 3 | 0.24745 | 1.9132E+00 | 2.5737E+00 | -1.4153E+01 | 4.6668E+01 | 0 | 0 | 0 |
| 4 | -21.885 | 5.1965E-01 | -3.4174E+00 | 1.2647E+01 | -3.1192E+01 | 2.929E+01 | 0 | 0 |
| 5 | -28.059 | -1.0459E+00 | 1.2095E+00 | -4.105E+00 | 7.7627E+00 | -7.8168E+00 | 7.5984E-01 | 0 |
| 6 | -0.65887 | -4.9772E-01 | -3.7584E-02 | 1.1644E+00 | -1.2425E+01 | 2.9713E+01 | -2.0779E+01 | 0 |
| 7 | -0.696 | 3.4437E-01 | -4.603E-01 | -1.4706E+00 | 1.8243E+00 | 2.3583E+00 | -2.9939E+00 | 0 |
| 8 | -1.6472 | -2.643E-01 | 4.2745E+00 | -2.5923E+01 | 6.8189E+01 | -8.3066E+01 | 3.8507E+01 | 0 |
| 9 | -1.3038 | 5.4982E-01 | 8.7275E-01 | -4.6129E+00 | 8.2569E+00 | -7.0119E+00 | 2.5548E+00 | -2.0006E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -25.93 | mm | 0.207 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.21 | mm | 0.00968 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 4, 5, 6, 9
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated -26.4316): weak meniscus, radius rounding (-26.43 vs
  -25.93).
