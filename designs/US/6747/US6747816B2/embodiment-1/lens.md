# Camera lens, 4 elements, 1 mm, f/2.95

- lens: US6747816B2/embodiment-1
- source: US6747816B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.95
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle, single focus lens". It
has 4 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.95, with a half field of
35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.34715 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.891 | 0.1566 | 1.49583 / 56.2 | element 1 |
| 2 | 1.0823 | 0.3564 | air |  |
| 3 | 3.2472 | 0.6713 | 1.7433 / 49.2 | element 2, asphere |
| 4 | -1.3549 | 0.6943 | air | asphere |
| 5 | -2.0177 | 0.1343 | 1.9229 / 20.9 | element 3 |
| 6 | -26.4449 | 0.0336 | air |  |
| 7 | 9.5207 | 0.7381 | 1.497 / 81.6 | element 4, asphere |
| 8 | -0.5805 | 1.074 | air | asphere |
| 9 | infinity | 0.2909 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.00001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.00056 | 4.2858E-01 | -6.7453E-01 | 1.8195E+00 | -1.2588E+00 |
| 4 | 0.00456 | 5.1631E-01 | -1.098E+00 | 3.5182E+00 | -2.9146E+00 |
| 7 | 0.00038 | -4.7005E-01 | 4.841E+00 | -2.0694E+00 | -6.8707E+00 |
| 8 | -0.28435 | 3.7555E-01 | 1.4637E+00 | -3.6114E+00 | 1.6012E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens.
