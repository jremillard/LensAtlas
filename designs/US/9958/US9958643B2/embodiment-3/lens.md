# Miniature camera lens, 4 elements, 1.331 mm, f/2

- lens: US9958643B2/embodiment-3
- source: US9958643B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.331
- f_number: 2
- half_field_deg: 37.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.331 mm at
f/2, with a half field of 37.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.517 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.83935305 | 0.175 | 1.584 / 29.88 | element 1, asphere |
| 2 | 0.779262354 | 0.085 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 0.623234619 | 0.285 | 1.545 / 55.96 | element 2, asphere |
| 5 | -11.00170615 | 0.123 | air | asphere |
| 6 | -0.364938387 | 0.175 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.410676892 | 0.05 | air | asphere |
| 8 | 1.0692297 | 0.175 | 1.642 / 22.46 | element 4, asphere |
| 9 | 0.820249597 | 0.138 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.5967 | 2.960488E+00 | -8.781953E+01 | 2.168917E+03 | -3.808808E+04 | 4.172494E+05 | -2.731712E+06 | 9.752197E+06 |
| 2 | -32.85895 | 5.065976E+00 | -1.155499E+02 | 1.873961E+02 | 4.119672E+04 | -9.858251E+05 | 1.068435E+07 | -5.730864E+07 |
| 4 | -0.3283737 | -7.17666E-01 | -5.059534E+01 | 2.209574E+03 | -6.23921E+04 | 9.875788E+05 | -9.081709E+06 | 4.401602E+07 |
| 5 | -27.15604 | 3.614461E-01 | -7.045897E+01 | 1.490315E+03 | -2.783463E+04 | 2.549608E+05 | -1.110874E+06 | 2.625091E+06 |
| 6 | -1.097425 | 2.214305E+00 | -8.731178E+01 | 2.841182E+03 | -5.162307E+04 | 5.492447E+05 | -3.05491E+06 | 7.919499E+06 |
| 7 | -1.384866 | -4.78089E+00 | 1.414294E+02 | -1.711255E+03 | 9.272611E+03 | 4.055356E+04 | -7.07376E+05 | 2.99254E+06 |
| 8 | -90 | -5.43865E+00 | 9.066051E+01 | -1.364068E+03 | 1.266697E+04 | -7.011162E+04 | 2.041429E+05 | -2.001005E+05 |
| 9 | -10.42971 | -5.344102E+00 | 5.295146E+01 | -4.481013E+02 | 2.489477E+03 | -8.594433E+03 | 1.680325E+04 | -1.520673E+04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.459442E+07 | 1.874089E+01 |
| 2 | 1.229646E+08 | 0 |
| 4 | -8.582584E+07 | 0 |
| 5 | -4.104192E+06 | 0 |
| 6 | -6.82218E+06 | 0 |
| 7 | -4.349295E+06 | 0 |
| 8 | -1.771508E+05 | 0 |
| 9 | 2.609779E+03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.331 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 238.535 | mm | 1.91 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.089 | mm | 0.00871 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.04 | mm | 0.0803 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.515 | mm | 0.0601 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 252.848): very weak meniscus element, so the small
  index difference (patent at 555 nm, printed d-line index) changes its focal length strongly.
- **Doubtful value** `f_element3` (calculated 10.2911): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
