# Camera lens, 7 elements, 5.71 mm, f/1.6

- lens: US9961244B2/embodiment-4
- source: US9961244B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.71
- f_number: 1.6
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing system, image
capturing device and electronic device". It has 7 elements and 4 aspheric surfaces. The focal length
is 5.71 mm at f/1.6, with a half field of 28.2 degrees.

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
- Half field: 28.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.71 | 1 | 1.569 / 56 | element 1 |
| 2 | 4.832 | 3.75 | air |  |
| 3 | 10.33 | 1.91 | 1.729 / 54.7 | element 2 |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 0.01 | air | stop |
| 6 | 7.209 | 2.47 | 1.743 / 49.3 | element 3 |
| 7 | -19.567 | 1.54 | air |  |
| 8 | -7.765 | 0.8 | 1.847 / 23.8 | element 4 |
| 9 | 5.183 | 3.61 | 1.804 / 46.6 | element 5 |
| 10 | -6.861 | 0.1 | air |  |
| 11 | 7.935 | 0.77 | 1.639 / 23.5 | element 6, asphere |
| 12 | 4.82 | 0.281 | air | asphere |
| 13 | 2.485 | 0.8 | 1.639 / 23.5 | element 7, asphere |
| 14 | 2.555 | 1 | air | asphere |
| 15 | infinity | 0.7 | 1.517 / 64.2 |  |
| 16 | infinity | 0.872 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 6.0103 | 1.0855E-03 | -2.3734E-03 | 3.6873E-04 | -6.793E-05 | 5.9222E-06 | -2.3883E-07 |
| 12 | 1.1713 | -1.4813E-02 | 1.828E-03 | -5.3879E-04 | 5.4902E-05 | -2.234E-06 | 6.2203E-20 |
| 13 | -4.3483 | -6.1667E-03 | -2.2264E-03 | 3.834E-04 | -1.8615E-05 | 4.009E-15 | 4.624E-17 |
| 14 | -0.51977 | -2.7827E-02 | 4.8473E-04 | 1.1935E-04 | -9.8418E-06 | -2.3161E-17 | -2.8404E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.71 | mm | 0.0228 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.04 | mm | 0.0803 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.17 | mm | 0.113 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.38 | mm | 0.059 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.24 | mm | 0.0339 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.26 | mm | 0.17 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 26 | mm | 0.208 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
