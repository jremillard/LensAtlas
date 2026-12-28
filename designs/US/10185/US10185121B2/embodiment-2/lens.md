# Miniature camera lens, 4 elements, 1.057 mm, f/2.03

- lens: US10185121B2/embodiment-2
- source: US10185121B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.057
- f_number: 2.03
- half_field_deg: 43.71
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.057 mm at
f/2.03, with a half field of 43.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.706 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.331813714 | 0.228 | 1.535 / 56.27 | element 1, asphere |
| 2 | -8.446919667 | 0.014 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | -14.45806528 | 0.347 | 1.535 / 56.27 | element 2, asphere |
| 5 | -0.517646901 | 0.092 | air | asphere |
| 6 | -0.200271154 | 0.186 | 1.642 / 22.455 | element 3, asphere |
| 7 | -0.304751928 | 0.025 | air | asphere |
| 8 | 0.655352231 | 0.271 | 1.642 / 22.455 | element 4, asphere |
| 9 | 0.618418086 | 0.141 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.308951 | 4.096948E-01 | -1.586217E+01 | -4.376258E+02 | 2.666734E+04 | -5.679208E+05 | 6.29785E+06 | -3.796686E+07 |
| 2 | 618.052 | -4.442368E+00 | 4.262068E+02 | -3.115787E+04 | 1.296275E+06 | -3.299585E+07 | 5.22521E+08 | -5.032166E+09 |
| 4 | -12.04081 | -4.740325E+00 | 2.744045E+02 | -1.75758E+04 | 6.196136E+05 | -1.3296E+07 | 1.73596E+08 | -1.338851E+09 |
| 5 | -21.31466 | -1.9531E+01 | 4.528299E+02 | -1.043515E+04 | 1.652989E+05 | -1.718422E+06 | 1.147029E+07 | -4.647002E+07 |
| 6 | -1.90081 | -6.791635E+00 | 3.105206E+02 | -9.50281E+03 | 1.81094E+05 | -2.143959E+06 | 1.602318E+07 | -7.334189E+07 |
| 7 | -6.294464 | -1.37589E+01 | 3.293478E+02 | -4.944519E+03 | 4.922497E+04 | -3.179791E+05 | 1.305551E+06 | -3.258203E+06 |
| 8 | -0.6268062 | -5.444732E-01 | -1.069172E+01 | 7.776263E+01 | -3.728942E+02 | 1.134101E+03 | -2.096031E+03 | 2.161775E+03 |
| 9 | -18.66268 | 2.511365E+00 | -1.678163E+01 | 5.702203E+01 | -1.268612E+02 | 1.84478E+02 | -1.709528E+02 | 9.427931E+01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.127544E+08 | -1.170157E+08 |
| 2 | 2.701862E+10 | -6.206941E+10 |
| 4 | 5.554209E+09 | -9.501532E+09 |
| 5 | 1.012471E+08 | -8.843804E+07 |
| 6 | 1.867505E+08 | -2.018276E+08 |
| 7 | 4.460982E+06 | -2.534585E+06 |
| 8 | -1.135789E+03 | 2.377931E+02 |
| 9 | -2.779823E+01 | 3.357036E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05665 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.163 | mm | 0.0173 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.992 | mm | 0.00794 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.012 | mm | 0.0241 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.972 | mm | 0.0718 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated 9.14591): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
