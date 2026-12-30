# Camera lens, 5 elements, 23.6 mm, f/2.65

- lens: US6088172A/embodiment-1
- source: US6088172A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.6
- f_number: 2.65
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Bright wide-angle lens". It has 5
elements and 4 aspheric surfaces. The focal length is 23.6 mm at f/2.65, with a half field of 35.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.435 | 1 | 1.58913 / 61.2 | element 1, asphere |
| 2 | -30.472 | 0.1 | air | asphere |
| 3 | 10.73 | 3.3 | 1.7725 / 49.6 | element 2 |
| 4 | -83.201 | 0.32 | air |  |
| 5 | -45.771 | 0.81 | 1.78471 / 25.7 | element 3 |
| 6 | 16.247 | 2.79 | air |  |
| 7 | 29.695 | 2 | 1.80501 / 39.6 | element 4 |
| 8 | -40.261 | 7.62 | air |  |
| 9 | -5.015 | 1.1 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -8.229 | 7.126558 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.232101 | -1.097335E-04 | 3.275809E-06 | -1.028661E-09 | -2.807342E-10 |
| 2 | 0.024925 | -4.840651E-05 | 2.453583E-06 | 2.91414E-08 | -6.199666E-10 |
| 9 | -0.4610933 | -1.64555E-04 | -4.033511E-06 | -2.632035E-08 | -1.186941E-10 |
| 10 | -0.203088 | 2.849651E-06 | -7.140121E-06 | 4.212446E-08 | 1.189653E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.6 | mm | 0.0944 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the shutter diaphragm is between the fourth and the fifth lens element,
  that is in front of surface 9. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
