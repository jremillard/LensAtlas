# Infrared lens, 4 elements, 1.74 mm, f/2.7

- lens: US10768394B2/embodiment-4
- source: US10768394B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.74
- f_number: 2.7
- half_field_deg: 40.7
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.74 mm at f/2.7, with a half field of 40.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.776 | 0.12 | 1.536 / 56.1 | element 1, asphere |
| 2 | -0.87 | -0.007 | air | asphere |
| 3 | infinity | 0.294 | air | stop |
| 4 | 10.85 | 0.501 | 1.535 / 56 | element 2, asphere |
| 5 | 35.155 | 0.381 | air | asphere |
| 6 | 1.735 | 0.949 | 1.535 / 56 | element 3, asphere |
| 7 | -0.876 | 0.549 | air | asphere |
| 8 | -0.398 | 0.704 | 1.641 / 19.5 | element 4, asphere |
| 9 | -0.541 | 0.2 | air | asphere |
| 10 | infinity | 0.145 | 1.508 / 64.2 |  |
| 11 | infinity | 0.236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.435 | 1.768E-01 | 2.2325E-01 | 1.1147E+00 | -7.7108E+00 | 0 | 0 | 0 |
| 2 | 1.9065 | 6.3051E-01 | 2.042E+00 | -5.6833E-01 | 1.7468E+01 | 0 | 0 | 0 |
| 4 | -99 | -7.9687E-01 | 8.4971E-01 | -6.3142E+00 | 1.4203E+01 | -1.5388E+01 | 0 | 0 |
| 5 | 99 | -8.9991E-01 | 3.2153E-01 | -4.1934E-01 | 6.2073E-01 | -2.9717E+00 | 3.0037E+00 | 0 |
| 6 | -3.5813 | -2.4479E-01 | -3.9865E-01 | 9.3729E-01 | -2.7521E+00 | 3.4968E+00 | -1.3853E+00 | 0 |
| 7 | -0.87001 | 3.3148E-01 | -6.6283E-01 | 6.0103E-01 | -4.3042E-01 | 2.1949E-01 | -3.3253E-02 | 0 |
| 8 | -2.0199 | 4.0613E-03 | -3.9208E-01 | 8.3666E-01 | -6.4258E-01 | 2.2323E-01 | -2.9004E-02 | 0 |
| 9 | -2.1072 | 1.1601E-01 | -3.4945E-01 | 4.2894E-01 | -2.9948E-01 | 1.217E-01 | -2.6193E-02 | 2.2607E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.00696 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.22 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 29.11 | mm | 0.233 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
