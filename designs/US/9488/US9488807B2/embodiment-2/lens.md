# Infrared lens, 5 elements, 5.73 mm, f/1.6

- lens: US9488807B2/embodiment-2
- source: US9488807B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.73
- f_number: 1.6
- half_field_deg: 30.1
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.73 mm at f/1.6, with a half field of 30.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.78 | air | stop |
| 2 | 2.414 | 1.218 | 1.537 / 55.9 | element 1, asphere |
| 3 | 4.444 | 0.179 | air | asphere |
| 4 | 2.372 | 0.4 | 1.614 / 23.4 | element 2, asphere |
| 5 | 2.393 | 0.769 | air | asphere |
| 6 | -47.722 | 1.703 | 1.537 / 55.9 | element 3, asphere |
| 7 | -81.015 | 0.195 | air | asphere |
| 8 | 4.733 | 0.867 | 1.523 / 55.8 | element 4, asphere |
| 9 | -2.389 | 0.265 | air | asphere |
| 10 | -4.043 | 0.362 | 1.549 / 42 | element 5, asphere |
| 11 | 2.174 | 0.6 | air | asphere |
| 12 | infinity | 0.175 | 1.51 / 64.2 |  |
| 13 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1732 | 1.9717E-02 | -6.8488E-04 | 4.4767E-04 | 2.8543E-04 | -2.8849E-04 | 9.8592E-05 | -1.2055E-05 |
| 3 | 4.5352 | -6.0714E-02 | 2.5679E-02 | -9.7543E-03 | 1.8429E-03 | -1.0381E-04 | -3.5083E-05 | 3.532E-07 |
| 4 | -3.5542 | -4.5799E-02 | -1.3145E-03 | 1.6778E-02 | -1.379E-02 | 6.1676E-03 | -1.5112E-03 | 1.5313E-04 |
| 5 | -15.008 | 9.9174E-02 | -1.4082E-01 | 1.4351E-01 | -9.8453E-02 | 4.418E-02 | -1.1423E-02 | 1.3103E-03 |
| 6 | -90 | -1.8403E-02 | 1.1632E-03 | -4.0807E-03 | 2.8547E-03 | -1.0254E-03 | 1.6669E-04 | 3.892E-06 |
| 7 | 90 | -4.6862E-02 | 3.7352E-03 | -5.814E-03 | 5.3692E-03 | -1.97E-03 | 3.4653E-04 | -2.3484E-05 |
| 8 | -39.089 | 2.8906E-02 | -2.3029E-02 | 6.3483E-03 | -2.8273E-03 | 8.6881E-04 | -1.1667E-04 | 5.5606E-06 |
| 9 | -16.377 | 3.3787E-02 | 1.1964E-02 | -1.4015E-02 | 4.567E-03 | -7.3152E-04 | 5.9359E-05 | -1.9599E-06 |
| 10 | -82.829 | -6.294E-02 | 1.8835E-02 | 4.2756E-04 | -9.75E-04 | 1.8173E-04 | -1.4554E-05 | 4.4832E-07 |
| 11 | -0.51965 | -1.251E-01 | 4.4616E-02 | -1.2571E-02 | 2.3599E-03 | -2.7962E-04 | 1.8704E-05 | -5.4183E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.73 | mm | 0.0229 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.14 | mm | 0.0651 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 53.37 | mm | 0.427 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -220.34 | mm | 1.76 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
