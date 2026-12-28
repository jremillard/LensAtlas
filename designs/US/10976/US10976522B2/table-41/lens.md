# Wide-angle lens, 5 elements, 8 mm, f/2.81

- lens: US10976522B2/table-41
- source: US10976522B2
- example: Table 41, TABLE-US-00041 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 2.81
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 5 elements
and 8 aspheric surfaces. The focal length is 8 mm at f/2.81, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.45 | 2.961 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 5.666 | 2.762 | air | asphere |
| 3 | 316.697 | 4.034 | 1.68893 / 31.2 | element 2, asphere |
| 4 | 9.448 | 4.356 | air | asphere |
| 5 | infinity | 1.025 | air | stop |
| 6 | infinity | 0.405 | air |  |
| 7 | 6.156 | 2.009 | 1.55332 / 71.7 | element 3, asphere |
| 8 | -5.677 | 1.511 | air | asphere |
| 9 | 11.6 | 0.7 | 1.94595 / 18 | element 4 |
| 10 | 5.554 | 0.266 | air |  |
| 11 | 9.201 | 2.47 | 1.55332 / 71.7 | element 5, asphere |
| 12 | -11.24 | 2 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.89298E-03 | 9.50491E-04 | -1.24181E-05 | -1.73384E-06 | 8.47286E-08 | -2.01585E-09 | 2.05276E-11 |
| 2 | -1 | -5.54668E-03 | 2.87774E-03 | 2.67249E-05 | -1.4617E-05 | 1.43244E-06 | -5.65306E-08 | 7.85141E-10 |
| 3 | -1 | 0 | 2.63174E-03 | -1.13023E-04 | 3.3921E-06 | -7.44324E-08 | 0 | 0 |
| 4 | -1 | 0 | 8.27717E-04 | -2.76696E-04 | 1.45274E-05 | -3.38235E-07 | 0 | 0 |
| 7 | 0 | 0 | -2.90329E-03 | -1.79388E-04 | -9.01462E-06 | 0 | 0 | 0 |
| 8 | 0 | 0 | 1.81098E-03 | -2.28901E-04 | -2.47345E-05 | 0 | 0 | 0 |
| 11 | 0 | 0 | 1.13985E-04 | 9.68772E-04 | -2.27813E-04 | 2.44565E-05 | -1.04221E-06 | 0 |
| 12 | 0 | 0 | -1.89986E-02 | 4.26755E-03 | -5.50878E-04 | 3.97413E-05 | -1.20401E-06 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | 2.50203E-14 | -1.28769E-15 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | TABLE-US-00041 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
