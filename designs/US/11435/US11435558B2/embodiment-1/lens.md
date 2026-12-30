# Miniature camera lens, 7 elements, 4.847 mm, f/1.55

- lens: US11435558B2/embodiment-1
- source: US11435558B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.847
- f_number: 1.55
- half_field_deg: 40.275
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.847 mm at f/1.55, with a half field
of 40.275 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.45 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.275 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.502 | 0.805 | 1.7893 / 50 | element 1, asphere |
| 2 | 3.767 | 0.048 | air | asphere |
| 3 | 3.106 | 0.353 | 1.5468 / 55.81 | element 2, asphere |
| 4 | 4.171 | 0.561 | air | asphere |
| 5 | 27.001 | 0.329 | 1.6667 / 20.53 | element 3, asphere |
| 6 | 7.101 | 0.11 | air | asphere |
| 7 | 195.344 | 0.341 | 1.6555 / 21.44 | element 4, asphere |
| 8 | 14.464 | 0.09 | air | asphere |
| 9 | 3.679 | 0.37 | 1.8066 / 45.53 | element 5, asphere |
| 10 | 2.407 | 0.06 | air | asphere |
| 11 | 2.383 | 0.45 | 1.5462 / 55.82 | element 6, asphere |
| 12 | 7.833 | 0.075 | air | asphere |
| 13 | 2.085 | 0.875 | 1.5363 / 55.69 | element 7, asphere |
| 14 | 2.554 | 0.535 | air | asphere |
| 15 | infinity | 0.21 | 1.5183 / 64.17 |  |
| 16 | infinity | 0.856 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.47175 | -0.0094359 | -0.0035277 | -2.3278E-04 | 9.6814E-04 | -7.3397E-04 | 2.0377E-04 | -2.5952E-05 |
| 2 | -19.888 | -0.030581 | 0.035452 | -0.01892 | 0.0055364 | -0.0014929 | 3.429E-04 | -4.1266E-05 |
| 3 | 1.8233 | -0.079223 | 0.067901 | -0.030384 | 0.01131 | -0.004875 | 0.0011386 | -1.7562E-04 |
| 4 | 5.0448 | 0.0047013 | -0.025277 | 0.064895 | -0.099168 | 0.075994 | -0.030964 | 0.005018 |
| 5 | 332.42 | -0.073924 | 0.066679 | -0.16278 | 0.1809 | -0.11288 | 0.039737 | -0.005924 |
| 6 | -97.28 | -0.054972 | 0.10181 | -0.19639 | 0.18292 | -0.099149 | 0.031843 | -0.0042345 |
| 7 | -926.19 | -0.055992 | 0.096997 | -0.11214 | 0.067196 | -0.019258 | 0.0021097 | -3.7081E-05 |
| 8 | -386.66 | -0.068748 | 0.043702 | -0.029184 | 0.011333 | 4.9147E-04 | -0.0016253 | 2.9652E-04 |
| 9 | -248.84 | -0.0061883 | -0.014209 | 0.03872 | -0.042074 | 0.018836 | -0.003903 | 3.1879E-04 |
| 10 | -76.195 | -0.096967 | 0.056138 | 0.01515 | -0.032593 | 0.014372 | -0.0026904 | 1.8732E-04 |
| 11 | -12.502 | 0.024478 | -0.10413 | 0.090524 | -0.041243 | 0.0098102 | -0.0011598 | 5.4859E-05 |
| 12 | -421.64 | 0.079756 | -0.12743 | 0.075812 | -0.025282 | 0.0047355 | -4.5784E-04 | 1.7806E-05 |
| 13 | -18.464 | -0.14821 | 0.047179 | -0.0050385 | -1.8194E-04 | 8.6959E-05 | -7.0338E-06 | 1.8681E-07 |
| 14 | -7.396 | -0.089209 | 0.034849 | -0.0083005 | 0.0011666 | -9.6579E-05 | 4.4002E-06 | -8.6294E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.847 | mm | 0.0194 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
