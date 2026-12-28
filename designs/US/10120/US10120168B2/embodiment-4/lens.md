# Camera lens, 4 elements, 10.892 mm, f/1.6

- lens: US10120168B2/embodiment-4
- source: US10120168B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.892
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 10.892 mm at
f/1.6, with a half field of 20 degrees.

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
- Half field: 20.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.047 | air | stop |
| 2 | 5.131202447 | 1.5 | 1.544 / 55.96 | element 1, asphere |
| 3 | 43.03988364 | 0.491 | air | asphere |
| 4 | 10.26088975 | 0.883 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.552563402 | 0.744 | air | asphere |
| 6 | 3.70614605 | 1.398 | 1.544 / 55.96 | element 3, asphere |
| 7 | 27.9528839 | 3.655 | air | asphere |
| 8 | 192.508176 | 1.54 | 1.544 / 55.96 | element 4, asphere |
| 9 | 6.186037833 | 0.189 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.13 |  |
| 11 | infinity | 1.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.538895 | 7.730177E-03 | -7.837261E-04 | 8.597484E-05 | -1.189916E-05 | 1.214557E-06 | -7.854607E-08 | 2.065441E-09 |
| 3 | 0 | 1.44753E-02 | -3.12966E-03 | 4.057657E-04 | -4.290652E-05 | 3.004918E-06 | -1.190481E-07 | 2.044074E-09 |
| 4 | 0 | 1.361408E-02 | -4.627437E-03 | 8.267098E-04 | -1.039245E-04 | 8.44231E-06 | -3.800183E-07 | 7.256007E-09 |
| 5 | 0 | -3.416844E-03 | -2.822138E-03 | 6.512478E-04 | -9.67941E-05 | 9.190625E-06 | -5.059643E-07 | 1.150144E-08 |
| 6 | 0 | -5.078473E-03 | -6.842036E-04 | 2.742819E-04 | -6.96458E-05 | 9.561965E-06 | -6.36494E-07 | 1.542565E-08 |
| 7 | 0 | 1.327401E-03 | -6.264659E-04 | 2.824803E-04 | -7.460511E-05 | 1.082719E-05 | -7.437857E-07 | 1.853339E-08 |
| 8 | 0 | -1.215851E-02 | -2.559966E-03 | 1.105516E-03 | -2.176317E-04 | 1.683624E-05 | 2.713177E-08 | -4.459697E-08 |
| 9 | -6.678996 | -1.025083E-02 | -4.651985E-05 | 1.735921E-04 | -3.47071E-05 | 3.049627E-06 | -1.217347E-07 | 1.733994E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.8924 | mm | 0.0436 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.527 | mm | 0.0842 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.615 | mm | 0.0689 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.672 | mm | 0.0614 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.745 | mm | 0.094 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -8.68787): printed focal lengths are computed at the
  555 nm reference wavelength; the V=20.4 index is a d-line value.
