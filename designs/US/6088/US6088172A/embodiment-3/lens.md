# Camera lens, 5 elements, 23.6 mm, f/2.65

- lens: US6088172A/embodiment-3
- source: US6088172A
- example: Embodiment 3, in text.md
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
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.838 | 1 | 1.5168 / 64.1 | element 1, asphere |
| 2 | -26.27 | 0.1 | air | asphere |
| 3 | 10.564 | 3.3 | 1.7725 / 49.6 | element 2 |
| 4 | -95.303 | 0.32 | air |  |
| 5 | -57 | 0.81 | 1.78471 / 25.7 | element 3 |
| 6 | 15.588 | 3.15 | air |  |
| 7 | 33.034 | 2 | 1.80501 / 39.6 | element 4 |
| 8 | -47.655 | 7.39 | air |  |
| 9 | -5.016 | 1.1 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -7.992 | 6.752465 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.258878 | -1.286995E-04 | 3.754987E-06 | -5.714172E-10 | -3.407478E-10 |
| 2 | 0.031273 | -5.969693E-05 | 2.782567E-06 | 3.331902E-08 | -7.266404E-10 |
| 9 | -0.3936861 | -1.560224E-04 | -4.096215E-06 | -2.393804E-08 | -7.476841E-11 |
| 10 | -0.2076911 | -4.92133E-05 | -1.204118E-06 | 3.382548E-08 | 1.068403E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.6 | mm | 0.0944 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the shutter diaphragm is between the third and the fourth lens element,
  that is in front of surface 7. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
