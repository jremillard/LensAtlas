# Miniature camera lens, 7 elements, 3.226 mm, f/1

- lens: US10078199B2/embodiment-3
- source: US10078199B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.226
- f_number: 1
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.226 mm at
f/1, with a half field of 37.5 degrees.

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
- Half field: 37.4996 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.95864736 | 1.297 | 1.565 / 58 | element 1, asphere |
| 2 | 5.992597791 | 3.323 | air | asphere |
| 3 | 20.63941977 | 0.86 | 1.565 / 58 | element 2, asphere |
| 4 | 6.601472449 | 3.313 | air | asphere |
| 5 | 14.27378118 | 21.473 | 1.661 / 20.4 | element 3, asphere |
| 6 | 10.87157017 | 1.011 | air | asphere |
| 7 | infinity | -0.955 | air | stop |
| 8 | 8.940829904 | 7.366 | 1.565 / 58 | element 4, asphere |
| 9 | -9.240354508 | 0.05 | air | asphere |
| 10 | 416.7872696 | 0.3 | 1.661 / 20.4 | element 5, asphere |
| 11 | 35.90119795 | 0.05 | air | asphere |
| 12 | 5.480558281 | 7.935 | 1.565 / 58 | element 6, asphere |
| 13 | 4.954999519 | 1.199 | air | asphere |
| 14 | 4.661821736 | 1.477 | 1.565 / 58 | element 7, asphere |
| 15 | 16.17088539 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.7471 | 8.377367E-06 | -4.622767E-07 | -3.461925E-09 | -3.969907E-12 |
| 2 | -0.3001143 | -2.291188E-04 | 9.454693E-08 | 6.523069E-08 | -1.545646E-09 |
| 3 | 3.499667 | -1.233213E-05 | 2.611459E-07 | -1.353632E-08 | -1.663205E-10 |
| 4 | -0.3534181 | 5.579657E-05 | -5.499508E-06 | 1.792546E-08 | -3.650659E-09 |
| 5 | 1.349835 | -1.338106E-04 | 6.276608E-08 | 4.305331E-08 | -5.934464E-10 |
| 6 | -0.336426 | -2.631633E-04 | 5.444066E-06 | -6.75695E-08 | 1.790256E-08 |
| 8 | -1.358782 | -1.409107E-04 | -6.724192E-06 | 1.772319E-07 | 2.105133E-09 |
| 9 | 0.4606561 | -5.006447E-05 | -8.619704E-07 | 7.171987E-08 | -3.073243E-09 |
| 10 | 50 | -2.894463E-04 | 1.270856E-06 | 4.244776E-09 | -6.199731E-10 |
| 11 | 38.91651 | -1.000502E-04 | -3.195582E-06 | -1.517354E-07 | 9.374921E-10 |
| 12 | -0.25733 | 2.021615E-06 | -5.38978E-06 | -3.072757E-08 | -1.470649E-09 |
| 13 | -3.401933 | 3.437801E-03 | 6.596214E-05 | 1.576595E-05 | -1.424655E-07 |
| 14 | 0.1604584 | -4.162403E-03 | -3.249781E-04 | -5.816681E-06 | -3.890479E-06 |
| 15 | -50 | 4.238849E-04 | -1.236021E-03 | 5.408547E-05 | -4.169966E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2262 | mm | 0.0129 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.478 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.513 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.858 | mm | 0.359 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.394 | mm | 0.0752 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -58.934 | mm | 0.471 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 20.434 | mm | 0.163 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 11.044 | mm | 0.0884 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 45.6468), `f_element5` (calculated -59.4515): printed
  focal lengths are computed at the 555 nm reference wavelength; the table's V=20.4 index is a
  d-line value (+0.006 at 555 nm reproduces the print).
