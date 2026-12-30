# Zoom lens, 7 elements, 4.762 mm, f/2.88

- lens: US7593166B2/example-i
- source: US7593166B2
- example: Example I, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.762
- f_number: 2.88
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.762 mm at f/2.88, with a half field
of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.101 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.85931 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.24553 | 1.5147 | air | asphere |
| 3 | 8.11887 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 13.20028 | 14.5363 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.51384 | 2.1 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -22.0327 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 4.05898 | 0.4769 | air |  |
| 9 | 15.44748 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -15.44748 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | -17.21651 | 2.7689 | air |  |
| 12 | 34.991 | 1.52 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -20.18062 | 4.5375 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.90253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.5041 | 1.005E-03 | -3.77E-05 | 1.551E-06 | -1.04E-08 | -8.23E-10 | 1.458E-11 |
| 3 | 0 | 1.068E-04 | -2.41E-05 | 1.066E-06 | -1.34E-08 | -3.81E-10 | 8.462E-12 |
| 6 | -0.206055 | -3.38E-04 | 2.708E-05 | -9.01E-06 | 1.047E-06 | 0 | 0 |
| 12 | 0 | 7.133E-05 | 1.092E-05 | -8.95E-07 | 0 | 0 | 0 |
| 13 | 0 | 4.84E-04 | -2.97E-05 | 4.478E-06 | -3.54E-07 | 8.473E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7618 | mm | 0.019 | printed | lens table of Example I in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.90255 | mm | 0.006 | printed | lens table of Example I in text.md |
| ih | image height of the chief ray, magnitude | 38.101 deg | 3.6 | mm | 0.072 | printed | lens table of Example I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
