# Miniature camera lens, 5 elements, 3.675 mm, f/1.6

- lens: US9482848B2/embodiment-3
- source: US9482848B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.675
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.675 mm at
f/1.6, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.376145 | air | stop |
| 2 | 1.45981 | 0.567437 | 1.565 / 58 | element 1, asphere |
| 3 | 4.31375 | 0.249005 | air | asphere |
| 4 | -2.00494 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -3.16999 | 0.05 | air | asphere |
| 6 | 1.85184 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.30872 | 0.427644 | air | asphere |
| 8 | -2.76127 | 0.748695 | 1.565 / 58 | element 4, asphere |
| 9 | -1.04596 | 0.344334 | air | asphere |
| 10 | -2.11786 | 0.317369 | 1.535 / 55.7 | element 5, asphere |
| 11 | 3.7405 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 1.045516 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.173696 | 1.96911E-05 | 2.30876E-02 | -5.12499E-02 | 3.2668E-02 | 1.00474E-02 | -3.40103E-02 |
| 3 | -14.265294 | -1.99113E-03 | -5.01571E-02 | -3.42535E-03 | -1.66254E-02 | -9.31697E-03 | 1.51508E-02 |
| 4 | -20.347465 | 1.47326E-02 | 3.68818E-02 | 1.57622E-02 | -1.54077E-02 | -2.66021E-02 | 4.68441E-02 |
| 5 | 4.612685 | 1.43585E-01 | 2.59978E-02 | -3.24951E-02 | 6.73854E-02 | -3.40724E-03 | -5.62357E-02 |
| 6 | -13.821092 | -1.1856E-01 | -1.21595E-01 | -7.46456E-02 | -5.35562E-02 | 1.51972E-01 | -5.05365E-02 |
| 7 | -2.622983 | -1.36574E-01 | -9.49082E-02 | 2.98285E-02 | 4.78483E-02 | -5.69399E-02 | 7.57389E-02 |
| 8 | 0.321708 | 1.12813E-02 | 4.65932E-02 | -4.59593E-02 | 1.13037E-02 | 2.20902E-02 | -9.91614E-03 |
| 9 | -3.087293 | -5.32657E-02 | -8.03051E-03 | 1.8095E-02 | -2.02981E-03 | -1.43493E-03 | 2.74401E-04 |
| 10 | -16.943551 | -6.36504E-02 | -4.90486E-02 | 4.88041E-03 | -5.79594E-03 | 1.64327E-02 | -8.61228E-03 |
| 11 | 0.875474 | -1.1109E-01 | 1.19319E-02 | -1.22885E-03 | -4.97975E-06 | -3.6065E-05 | -3.33284E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67463 | mm | 0.0147 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.63183 | mm | 0.0291 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.92996 | mm | 0.0714 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.1679 | mm | 0.0973 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.56565 | mm | 0.0205 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.47249 | mm | 0.0198 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.0001 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -9.00143): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (-8.930 vs -9.001).
- **Doubtful value** `f_element3` (calculated 12.2791): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (12.168 vs 12.279).
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
