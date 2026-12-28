# Wide-angle lens, 5 elements, 1.235 mm, f/2.45

- lens: US12366728B2/embodiment-4
- source: US12366728B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.235
- f_number: 2.45
- half_field_deg: 60.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
acquisition module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.235 mm at f/2.45, with a half field of 60.99 degrees.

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
- Half field: 60.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.319 | 0.352 | 1.535 / 55.79 | element 1, asphere |
| 2 | 0.73 | 0.342 | air | asphere |
| 3 | 0.994 | 0.594 | 1.661 / 20.37 | element 2, asphere |
| 4 | 1.651 | 0.238 | air | asphere |
| 5 | infinity | 0.018 | air | stop in the patent, stop |
| 6 | 3.088 | 0.846 | 1.535 / 55.79 | 5 in the patent, element 3, asphere |
| 7 | -0.904 | 0.05 | air | 6 in the patent, asphere |
| 8 | -2.071 | 0.346 | 1.661 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -100 | 0.393 | air | 8 in the patent, asphere |
| 10 | 0.813 | 0.769 | 1.535 / 55.788 | 9 in the patent, element 5, asphere |
| 11 | 1.624 | 0.307 | air | 10 in the patent, asphere |
| 12 | infinity | 0.211 | 1.517 / 64.167 | 11 in the patent |
| 13 | infinity | 0.369 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.18 | 1.465E-01 | -2.381E-01 | 2.341E-01 | -1.371E-01 | 4.756E-02 | -8.317E-03 | 9.077E-05 |
| 2 | -1.274 | 3.954E-01 | -1.733E+00 | 7.693E+00 | -3.095E+01 | 7.797E+01 | -1.082E+02 | 7.499E+01 |
| 3 | 0.06809 | -3.368E-02 | -6.819E-01 | 5.813E+00 | -3.298E+01 | 1.129E+02 | -2.12E+02 | 1.998E+02 |
| 4 | 5.968 | -1.434E-02 | 9.135E+00 | -1.816E+02 | 2.279E+03 | -1.742E+04 | 8.201E+04 | -2.302E+05 |
| 6 | -0.4996 | 2.843E-01 | -1.856E+01 | 7.277E+02 | -1.686E+04 | 2.386E+05 | -2.088E+06 | 1.099E+07 |
| 7 | 0.2119 | -3.288E-01 | 3.072E+00 | -1.928E+01 | 5.661E+01 | -9.732E+01 | 1.015E+02 | -5.035E+01 |
| 8 | -3.119 | -1.383E+00 | 1.284E+01 | -1.021E+02 | 5.568E+02 | -2.147E+03 | 5.58E+03 | -9.221E+03 |
| 9 | 99 | -1.479E+00 | 7.201E+00 | -2.878E+01 | 8.473E+01 | -1.761E+02 | 2.468E+02 | -2.201E+02 |
| 10 | -4.203 | -1.607E-01 | 2.353E-01 | -3.579E-01 | 4.205E-01 | -3.735E-01 | 2.343E-01 | -9.672E-02 |
| 11 | -6.315 | -1.509E-01 | 1.577E-01 | -1.317E-01 | 6.259E-02 | -5.833E-03 | -1.045E-02 | 5.625E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.022E-04 | -2.276E-05 |
| 2 | -1.615E+01 | -3.919E+00 |
| 3 | -6.014E+01 | -1.797E+01 |
| 4 | 3.492E+05 | -2.175E+05 |
| 6 | -3.174E+07 | 3.85E+07 |
| 7 | 0 | 0 |
| 8 | 8.723E+03 | -3.579E+03 |
| 9 | 1.124E+02 | -2.496E+01 |
| 10 | 2.295E-02 | -2.312E-03 |
| 11 | -1.189E-03 | 9.498E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.235 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.421 | mm | 0.0114 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.778 | mm | 0.0222 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.411 | mm | 0.0113 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.204 | mm | 0.0256 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.286 | mm | 0.0183 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
