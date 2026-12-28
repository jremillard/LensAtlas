# Miniature camera lens, 5 elements, 3.38 mm, f/2.2

- lens: US10101561B2/embodiment-2
- source: US10101561B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical imaging
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.38 mm at f/2.2, with a half
field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.217 | air |  |
| 2 | infinity | -0.217 | air | stop |
| 3 | 1.178 | 0.479 | 1.544 / 56 | element 1, asphere |
| 4 | 8.738 | 0.03 | air | asphere |
| 5 | 32.18 | 0.235 | 1.65 / 21.4 | element 2, asphere |
| 6 | 3.184 | 0.302 | air | asphere |
| 7 | -349.718 | 0.249 | 1.65 / 21.4 | element 3, asphere |
| 8 | 21.541 | 0.398 | air | asphere |
| 9 | -6.868 | 0.612 | 1.544 / 56 | element 4, asphere |
| 10 | -1.184 | 0.314 | air | asphere |
| 11 | 24.842 | 0.3 | 1.544 / 56 | element 5, asphere |
| 12 | 1.09 | 0.363 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -7.6371 | 5.5787E-01 | -9.3531E-01 | 1.4911E+00 | -1.6239E+00 | 9.6296E-01 | -7.2646E-01 |
| 4 | 119.14 | -2.0178E-01 | -3.632E-01 | 6.1042E+00 | -2.1073E+01 | 2.8659E+01 | -1.4563E+01 |
| 5 | -199.6 | -8.895E-02 | 1.8722E-01 | 4.0242E+00 | -1.5074E+01 | 2.0373E+01 | -9.3949E+00 |
| 6 | 11.417 | 2.7029E-02 | 5.6596E-01 | -1.2911E+00 | 3.9048E+00 | -7.0746E+00 | 5.8512E+00 |
| 7 | -200 | -2.9195E-01 | -2.4059E-01 | 1.5911E+00 | -4.8907E+00 | 8.1596E+00 | -5.3296E+00 |
| 8 | -87.006 | -2.0522E-01 | -2.0239E-01 | 7.6323E-01 | -1.4413E+00 | 1.7155E+00 | -7.6326E-01 |
| 9 | 15.175 | 1.0931E-01 | -1.5455E-01 | 3.819E-03 | 2.7054E-02 | 6.659E-03 | -4.13E-03 |
| 10 | -7.6482 | -5.661E-02 | 2.3393E-01 | -3.5107E-01 | 2.3983E-01 | -7.927E-02 | 1.009E-02 |
| 11 | -187.61 | -1.2258E-01 | -1.981E-02 | 5.6925E-02 | -2.319E-02 | 3.863E-03 | -2.4E-04 |
| 12 | -5.7726 | -1.4497E-01 | 7.4706E-02 | -2.926E-02 | 7.215E-03 | -9.5E-04 | 5.11E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.438 | mm | 0.0195 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.393 | mm | 0.0431 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.868 | mm | 0.247 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.523 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.096 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -5.45377), `f_element3` (calculated -31.2089): all
  low-Abbe elements print about 1% shorter focal lengths than the d-line index gives, while V=56
  elements match; consistent with computation near 546-555 nm (no wavelength stated).
