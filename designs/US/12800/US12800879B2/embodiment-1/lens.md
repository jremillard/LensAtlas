# Wide-angle lens, 8 elements, 2.749 mm, f/1.8

- lens: US12800879B2/embodiment-1
- source: US12800879B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.749
- f_number: 1.8
- half_field_deg: 79.695
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 8
elements and 8 aspheric surfaces. The focal length is 2.749 mm at f/1.8, with a half field of
79.695 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.027 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.164 | 0.7 | 2.0033 / 28.32 | element 1 |
| 2 | 3.291 | 2.542 | air |  |
| 3 | -10.875 | 3.605 | 1.8514 / 40.07 | element 2, asphere |
| 4 | -4.47 | 0.298 | air | asphere |
| 5 | -2.906 | 0.6 | 1.4959 / 81.65 | element 3, asphere |
| 6 | 15.972 | 0.108 | air | asphere |
| 7 | 11.392 | 3.547 | 2.0007 / 25.44 | element 4 |
| 8 | 48.112 | 0.12 | air |  |
| 9 | 4.574 | 2.498 | 1.4959 / 81.65 | element 5, asphere |
| 10 | -4.213 | 0.115 | air | asphere |
| 11 | 7.002 | 2.277 | 1.497 / 81.6 | element 6 |
| 12 | -3.724 | 0 | air |  |
| 13 | -3.724 | 0.519 | 1.8052 / 25.48 | element 7 |
| 14 | 6.262 | 1.468 | air |  |
| 15 | 25.02 | 1.603 | 1.7738 / 47.17 | element 8, asphere |
| 16 | -7.036 | 0.5 | air | asphere |
| 17 | infinity | 0.5 | 1.5233 / 54.52 |  |
| 18 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.0952 | 9.2876E-04 | -1.6543E-04 | 2.1504E-05 | -4.9095E-06 | 6.5918E-07 | -4.9372E-08 | 1.578E-09 |
| 4 | -0.32536 | 7.187E-03 | -1.6268E-03 | 2.5824E-04 | -2.1183E-05 | 3.1668E-07 | 8.3961E-08 | -4.6585E-09 |
| 5 | -2.3462 | 9.9827E-03 | -5.7279E-03 | 1.8625E-03 | -3.6627E-04 | 4.3925E-05 | -2.9448E-06 | 8.4213E-08 |
| 6 | -6.5124 | 2.929E-03 | -1.6953E-03 | 9.6389E-04 | -2.3428E-04 | 3.2577E-05 | -2.4368E-06 | 7.4744E-08 |
| 9 | 0.32549 | -5.5661E-03 | 6.5346E-04 | -1.9589E-04 | 5.499E-05 | -9.961E-06 | 9.693E-07 | -3.8653E-08 |
| 10 | -1.1348 | 3.6127E-04 | -1.1343E-04 | 5.8739E-05 | -1.8762E-05 | 3.4987E-06 | -3.3425E-07 | 1.3007E-08 |
| 15 | -0.48735 | 1.6486E-03 | 1.5025E-04 | -4.4037E-05 | 8.9871E-06 | -1.034E-06 | 6.2087E-08 | -1.5113E-09 |
| 16 | -30.807 | -7.8264E-03 | 2.2895E-03 | -4.2858E-04 | 5.8303E-05 | -4.9779E-06 | 2.3764E-07 | -4.8267E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.749 | mm | 0.011 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Image height 3.968 mm (half of the printed image circle).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
