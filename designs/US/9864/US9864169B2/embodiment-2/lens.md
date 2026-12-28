# Wide-angle lens, 4 elements, 3.204 mm, f/2.195

- lens: US9864169B2/embodiment-2
- source: US9864169B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.204
- f_number: 2.195
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 4 elements and 6 aspheric surfaces. The focal length is 3.204 mm at
f/2.19, with a half field of 60 degrees.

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
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.55132457 | 0.4 | 1.62 / 60.32 | element 1 |
| 2 | 3.786170395 | 10.159 | air |  |
| 3 | 5.514297637 | 1.137 | 1.514 / 56.55 | element 2, asphere |
| 4 | -5.622467525 | 0.025 | air | asphere |
| 5 | infinity | 2.401 | air | stop |
| 6 | -6.238929767 | 0.703 | 1.642 / 22.46 | element 3, asphere |
| 7 | 4.17933723 | 0.288 | air | asphere |
| 8 | 4.480063294 | 2.5 | 1.544 / 56.09 | element 4, asphere |
| 9 | -3.839895263 | 2.636 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.13 |  |
| 11 | infinity | 2.051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.692948 | 1.642107E-03 | 1.994389E-05 | 4.697419E-06 | -1.269167E-06 |
| 4 | -11.68885 | -4.817611E-03 | 9.298944E-04 | -1.14354E-04 | 6.167608E-06 |
| 6 | -6.409486 | -1.907146E-02 | 1.367434E-03 | -1.146448E-04 | 1.953134E-06 |
| 7 | -0.7467641 | -2.173473E-02 | 1.803852E-03 | -1.851475E-04 | 7.040105E-06 |
| 8 | -1.354939 | -4.942691E-03 | 2.354642E-06 | 3.905214E-05 | -4.822073E-06 |
| 9 | -0.5848463 | 2.636232E-03 | 2.577946E-04 | 2.710188E-05 | -3.457567E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2045 | mm | 0.0128 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.343 | mm | 0.0507 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.587 | mm | 0.0447 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.765 | mm | 0.0301 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.237 | mm | 0.0339 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -3.7982): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
