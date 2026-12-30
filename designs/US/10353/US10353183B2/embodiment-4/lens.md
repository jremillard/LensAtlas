# Miniature camera lens, 9 elements, 7.351 mm, f/1.2

- lens: US10353183B2/embodiment-4
- source: US10353183B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.351
- f_number: 1.2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 9 elements and 16 aspheric surfaces. The focal length is 7.351 mm at
f/1.2, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.6575 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.6954904 | 8.6 | 1.544 / 55.96 | element 1, asphere |
| 2 | 6.568941867 | 16.614 | air | asphere |
| 3 | infinity | -1.315 | air |  |
| 4 | 22.94517365 | 4.294 | 1.544 / 55.96 | element 2, asphere |
| 5 | -16.77705805 | 0.05 | air | asphere |
| 6 | 13.44795534 | 3.884 | 1.515 / 56.55 | element 3, asphere |
| 7 | 20.13686684 | 3.66 | air | asphere |
| 8 | -55.39944223 | 1.62 | 1.661 / 20.4 | element 4, asphere |
| 9 | 11.5711111 | 0.171 | air | asphere |
| 10 | 10.77965569 | 5.315 | 1.544 / 55.96 | element 5, asphere |
| 11 | -23.5686615 | 0.05 | air | asphere |
| 12 | 12.08398012 | 4.171 | 1.544 / 55.96 | element 6, asphere |
| 13 | 97.50158878 | 0.05 | air | asphere |
| 14 | 10.30872998 | 0.692 | 1.661 / 20.4 | element 7, asphere |
| 15 | 6.165671024 | 2.175 | air | asphere |
| 16 | 5.723746497 | 1.923 | 1.544 / 55.96 | element 8, asphere |
| 17 | 7.168238668 | 1 | air | asphere |
| 18 | infinity | 0.2 | 1.517 / 64.2 | element 9 |
| 19 | infinity | 1.836 | air |  |
| 20 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 41.62173 | 5.696825E-05 | -3.948685E-07 | 1.064376E-09 | -1.046427E-12 |
| 2 | -0.4456479 | 1.533973E-04 | 6.5873E-07 | -7.40512E-08 | 3.612675E-10 |
| 4 | 3.50862 | 2.998711E-05 | -7.122507E-07 | -9.327143E-09 | 3.900179E-11 |
| 5 | -2.181717 | 1.454477E-04 | -1.991189E-06 | 1.672638E-09 | 5.44145E-11 |
| 6 | 0.3278148 | -9.184153E-05 | 1.346556E-06 | -2.570461E-08 | 2.865578E-10 |
| 7 | -19.31871 | -2.53277E-04 | 1.885319E-06 | -1.364221E-08 | 9.765145E-12 |
| 8 | 44.38016 | -3.969781E-04 | -6.172439E-06 | 9.317159E-08 | 1.926038E-11 |
| 9 | -0.6952504 | -5.102723E-04 | 2.582546E-06 | -2.330575E-08 | 1.666311E-10 |
| 10 | -5.144362 | -5.520288E-05 | -2.833263E-07 | 5.426657E-08 | -2.058989E-10 |
| 11 | -25.29828 | -3.640385E-04 | -6.991748E-07 | 1.280869E-07 | -2.559769E-10 |
| 12 | -2.733105 | 3.819645E-05 | -2.690161E-06 | -4.230006E-09 | 8.178203E-10 |
| 13 | -50 | -3.59574E-04 | -1.287528E-06 | -2.006667E-09 | 1.297532E-09 |
| 14 | -50 | -2.634817E-04 | -3.126289E-06 | 1.783224E-08 | 6.8441E-10 |
| 15 | -15.54674 | 2.42033E-04 | -4.577104E-07 | -1.103309E-07 | 2.551532E-09 |
| 16 | -5.190028 | -1.007866E-03 | -6.233402E-06 | 3.841973E-08 | 2.049076E-09 |
| 17 | -8.32018 | -9.167006E-04 | -6.252415E-06 | 9.001111E-08 | 1.889218E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.3505 | mm | 0.0294 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent.
