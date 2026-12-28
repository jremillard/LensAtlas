# Infrared lens, 4 elements, 6.19 mm, f/2.7

- lens: US8891178B2/embodiment-3
- source: US8891178B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.19
- f_number: 2.7
- half_field_deg: 24.2
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 6.19 mm at f/2.7, with a half field of 24.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.8 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8076 | 2.052 | 1.524 | element 1, asphere |
| 2 | 3.0779 | 1.391 | air | asphere |
| 3 | infinity | 0.252 | air | stop |
| 4 | -2.58758 | 1.49 | 1.524 | element 2, asphere |
| 5 | -4.7129 | 0.1 | air | asphere |
| 6 | 2.37285 | 2.5 | 1.524 | element 3, asphere |
| 7 | -2.17497 | 0.165 | air | asphere |
| 8 | -1.56632 | 1.197 | 1.593 | element 4, asphere |
| 9 | -4.4025 | 2 | air | asphere |
| 10 | infinity | 0.3 | 1.51 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.55 | 1.51 |  |
| 13 | infinity | 2.463 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.95546 | 1.02174E-02 | -3.01884E-04 | 3.74596E-05 | -2.77836E-06 | 0 | 0 |
| 2 | -10 | 7.63173E-02 | -1.21387E-02 | 6.85397E-03 | -1.00465E-03 | 0 | 0 |
| 4 | -1.04599 | 4.88759E-02 | -2.79226E-02 | 2.18581E-02 | -2.15092E-02 | 1.22684E-02 | -2.95526E-03 |
| 5 | -10 | -1.92121E-02 | -4.16144E-03 | 2.04234E-03 | -1.0659E-03 | 2.67127E-04 | -3.0959E-05 |
| 6 | -1.4478 | -1.7159E-02 | 3.20644E-03 | -6.8181E-04 | 3.41723E-05 | 0 | 0 |
| 7 | -2.46197 | 2.34147E-03 | 1.87373E-03 | -6.24308E-04 | 4.95997E-05 | 0 | 0 |
| 8 | -1.82791 | 2.70212E-02 | -3.11978E-03 | 1.89407E-04 | -2.10725E-06 | 0 | 0 |
| 9 | -9.23184 | 1.70206E-02 | 6.5623E-04 | -4.13177E-04 | 2.38842E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.19 | mm | 0.0248 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.86 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.44 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- Indices and focal lengths are for 800 nm; no Abbe numbers are printed.
