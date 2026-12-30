# Zoom projection lens, 11 elements, 0.994 to 1.194 mm, f/1.6

- lens: US7522348B2/example-1
- source: US7522348B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.994 to 1.194
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 0.994 to 1.194 mm at f/1.6. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d12 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 0.994 | 1.6 | 1.042 | 0.661 | 0.042 | 0.089 | -0.007208047 |
| 2 | 1.09 | not given | 0.891 | 0.608 | 0.127 | 0.209 | -0.009604763 |
| 3 | 1.194 | not given | 0.753 | 0.555 | 0.223 | 0.302 | -0.01103835 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.901 | 0.088 | 1.713 / 53.9 | element 1 |
| 2 | 1.069 | 0.053 | air |  |
| 3 | 0.479 | 0.113 | 1.53159 / 55.4 | element 2, asphere |
| 4 | 0.372 | d4 | air | asphere |
| 5 | -43.168 | 0.141 | 1.834 / 37.2 | element 3 |
| 6 | -3.935 | 0.01 | air |  |
| 7 | 2.115 | 0.226 | 1.7725 / 49.6 | element 4 |
| 8 | -7.411 | d8 | air |  |
| 9 | -18.698 | 0.049 | 1.51742 / 52.4 | element 5 |
| 10 | 1.57 | 0.059 | air |  |
| 11 | 1.125 | 0.219 | 1.48749 / 70.2 | element 6 |
| 12 | -2.055 | d12 | air |  |
| 13 | 1.258 | 0.049 | 1.713 / 53.9 | element 7 |
| 14 | 0.758 | 0.287 | air |  |
| 15 | -0.633 | 0.054 | 1.7552 / 27.5 | element 8 |
| 16 | 2.35 | 0.345 | 1.48749 / 70.2 | element 9 |
| 17 | -0.9 | 0.01 | air |  |
| 18 | infinity | 0.228 | 1.7725 / 49.6 | element 10 |
| 19 | -1.577 | d19 | air |  |
| 20 | 2.591 | 0.262 | 1.713 / 53.9 | element 11 |
| 21 | -3.585 | 0.344 | air |  |
| 22 | infinity | 1.252 | 1.51633 / 64.1 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.4875708 | 1.4707017E+00 | -5.7414626E+00 | 4.7837822E+00 | -1.331505E+00 | 1.63264E+01 | -3.2633208E+01 | 1.4725443E+01 | 7.4637088E+00 | -3.1650244E+00 | -2.0178408E+00 | 7.3569086E-03 |
| 4 | -1.1981091 | 3.1760446E-01 | -9.8776861E+00 | 2.301413E+01 | -1.7925391E+01 | 4.9395198E-01 | 3.1193861E+00 | 2.0634507E+00 | -1.8425242E+00 | 5.3985866E-01 | -1.8507288E-01 | -2.7933799E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.994 | mm | 0.00398 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1.09 | mm | 0.00436 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 1.194 | mm | 0.00478 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- Only the F-number of the wide end is given, in the text. The field is not given.
- The printed focal lengths are for an object at infinity. The table also gives a reduction ratio of
  about 0.01, which is an object about 100 focal lengths away; the image is then at the last
  surface.
- Surface 4, A7: the exponent of ten is missing in the text ("x 10^"). Used is 10^1. Every other
  power leaves the rays without a focus.
- Surface 9 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
