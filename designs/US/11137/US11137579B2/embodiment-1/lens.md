# Miniature camera lens, 7 elements, 4.065 mm, f/1.78

- lens: US11137579B2/embodiment-1
- source: US11137579B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.065
- f_number: 1.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising seven lenses of +--++--, ++-+++- or ++--++- refractive powers". It has 7 elements and 14
aspheric surfaces. The focal length is 4.065 mm at f/1.78.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.163 | 0.571 | 1.5438 / 56.03 | element 1, asphere |
| 2 | 5.494 | 0.068 | air | asphere |
| 3 | 3.878 | 0.392 | 1.661 / 20.53 | element 2, asphere |
| 4 | 3.06 | 0.496 | air | asphere |
| 5 | -4.876 | 0.209 | 1.661 / 20.53 | element 3, asphere |
| 6 | -6.985 | 0.034 | air | asphere |
| 7 | 7.046 | 0.49 | 1.5438 / 56.03 | element 4, asphere |
| 8 | -264.433 | 0.525 | air | asphere |
| 9 | -60.511 | 0.876 | 1.5438 / 56.03 | element 5, asphere |
| 10 | -1.113 | 0.036 | air | asphere |
| 11 | -6.31 | 0.358 | 1.8727 / 23.25 | element 6, asphere |
| 12 | -7.628 | 0.279 | air | asphere |
| 13 | -4.252 | 0.311 | 1.5438 / 56.03 | element 7, asphere |
| 14 | 1.336 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.08359 | 0.011053 | 0.0060047 | -0.0018777 | 0.0016003 | 0.0019599 | 5.7286E-04 | -9.7705E-04 |
| 2 | -84.713 | -0.0044455 | 0.0018224 | 0.0050208 | -9.4957E-04 | -0.0047216 | -0.001305 | 0.001527 |
| 3 | -23.656 | -0.028018 | -0.0071284 | 0.0026912 | -0.0037667 | 0.0011296 | -2.1904E-04 | 8.4268E-04 |
| 4 | -4.0229 | -0.0065252 | -0.012712 | -0.0010869 | -0.0014324 | 4.7019E-04 | 3.9746E-04 | 0.0041805 |
| 5 | 16.383 | -0.00675 | -0.04219 | -0.024444 | 3.1314E-04 | 0.0038525 | -0.0059893 | 0.0014913 |
| 6 | 23.732 | -0.0071542 | -0.036143 | -0.0053612 | 0.0055801 | 0.0041053 | 5.4795E-04 | -0.0024571 |
| 7 | 7.5495 | -0.062764 | 0.011203 | 0.0034762 | -3.4135E-04 | -1.867E-04 | 6.9992E-05 | -2.3452E-05 |
| 8 | 89.368 | -0.063459 | 0.001849 | -2.7993E-04 | -0.0010561 | -2.3173E-04 | 1.7931E-04 | 1.4989E-04 |
| 9 | -77.696 | -0.030765 | 0.0018468 | 0.0017306 | -0.0012467 | -1.3578E-04 | 3.5246E-05 | 1.1E-05 |
| 10 | -3.8261 | -0.057223 | 0.018554 | -1.966E-04 | -1.8741E-04 | -4.6606E-05 | 3.1382E-06 | -2.9339E-06 |
| 11 | 2.8756 | -0.012353 | 1.0155E-04 | 1.0505E-04 | 9.4233E-06 | 2.6515E-06 | 6.4006E-07 | -1.7202E-08 |
| 12 | -27.044 | -0.011017 | 2.2877E-04 | 3.9649E-05 | 3.3702E-06 | -8.0932E-07 | -2.1171E-08 | 7.5742E-08 |
| 13 | 0.13353 | -5.7568E-04 | 0.0024355 | 1.6024E-05 | -1.5242E-05 | -7.9868E-07 | 2.5649E-10 | 4.8266E-09 |
| 14 | -8.2874 | -0.020294 | 0.0038081 | -4.6906E-04 | 1.9741E-05 | 9.025E-07 | -1.9494E-09 | -6.8118E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.065 | mm | 0.0163 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
