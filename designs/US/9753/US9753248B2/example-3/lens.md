# Camera lens, 5 elements, 4.63 mm

- lens: US9753248B2/example-3
- source: US9753248B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 1.9
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 5 aspheric surfaces. The focal length is 4.63 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261.0322 | 0.8 | 1.58913 / 61.1 | element 1 |
| 2 | 2.9871 | 2.452 | air |  |
| 3 | 7.9914 | 4.08 | 1.83481 / 42.71 | element 2 |
| 4 | -6.1333 | -0.1 | air |  |
| 5 | infinity | 1.7614 | air | stop |
| 6 | -3.2426 | 0.75 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 6.1442 | 0.15 | air | asphere |
| 8 | 4.4753 | 1.7 | 1.53158 / 55.5 | element 4, asphere |
| 9 | -4.7372 | 0.22 | air | asphere |
| 10 | 6.6076 | 1.75 | 1.53158 / 55.5 | element 5, asphere |
| 11 | infinity | 4 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | -1.1255624E-03 | -1.1939386E-03 | 1.2228935E-03 | -3.2046067E-04 | -1.8702067E-04 | 6.1262604E-05 | 2.5486955E-06 |
| 7 | -1 | -1.3516087E-02 | -2.2354906E-04 | 1.615167E-04 | -4.5632691E-04 | 6.0493479E-04 | -2.8669432E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.2603121E-02 | 4.4795795E-03 | -1.0765295E-04 | -1.7425659E-04 | -1.2410642E-04 | 6.0352854E-06 | 4.715884E-05 |
| 9 | -1 | 0 | -3.5844275E-04 | 0 | -8.6507181E-05 | 0 | 0 | 0 |
| 10 | -1 | -6.384835E-04 | -3.7152329E-03 | 1.1129135E-03 | -6.4367111E-05 | -2.662617E-04 | 7.694595E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -5.0534565E-06 |
| 7 | -1.4400348E-05 |
| 8 | -1.4901146E-05 |
| 9 | 0 |
| 10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
