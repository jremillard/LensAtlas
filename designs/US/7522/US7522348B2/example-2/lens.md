# Zoom projection lens, 11 elements, 0.996 to 1.196 mm, f/1.8

- lens: US7522348B2/example-2
- source: US7522348B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.996 to 1.196
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 0.996 to 1.196 mm at f/1.8. The last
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
| 1 | 0.996 | 1.8 | 1.053 | 0.865 | 0.037 | 0.235 | -0.008480993 |
| 2 | 1.091 | not given | 0.922 | 0.81 | 0.193 | 0.265 | -0.0106485 |
| 3 | 1.196 | not given | 0.802 | 0.748 | 0.367 | 0.273 | -0.01291768 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.71 | 0.095 | 1.56384 / 60.7 | element 1 |
| 2 | 1.039 | 0.115 | air |  |
| 3 | 0.547 | 0.121 | 1.53159 / 55.4 | element 2, asphere |
| 4 | 0.388 | d4 | air | asphere |
| 5 | 5.45 | 0.217 | 1.834 / 37.2 | element 3 |
| 6 | -2.867 | 0.011 | air |  |
| 7 | 1.627 | 0.134 | 1.7725 / 49.6 | element 4 |
| 8 | 2.232 | d8 | air |  |
| 9 | 3.87 | 0.053 | 1.69895 / 30.1 | element 5 |
| 10 | 1.213 | 0.041 | air |  |
| 11 | 1.121 | 0.235 | 1.48749 / 70.2 | element 6 |
| 12 | -1.915 | d12 | air |  |
| 13 | 1.372 | 0.053 | 1.62041 / 60.3 | element 7 |
| 14 | 0.882 | 0.235 | air |  |
| 15 | -0.746 | 0.058 | 1.834 / 37.2 | element 8 |
| 16 | 2.716 | 0.362 | 1.497 / 81.6 | element 9 |
| 17 | -0.82 | 0.011 | air |  |
| 18 | 8.15 | 0.232 | 1.56384 / 60.7 | element 10 |
| 19 | -2.018 | d19 | air |  |
| 20 | 2.969 | 0.304 | 1.62041 / 60.3 | element 11 |
| 21 | -2.652 | 0.468 | air |  |
| 22 | infinity | 1.419 | 1.51633 / 64.1 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.7088768 | 1.4443614E+00 | -5.1486611E+00 | 4.8952889E+00 | -1.3587737E+00 | 8.6326766E+00 | -1.9324393E+01 | 9.5706145E+00 | 6.1221299E+00 | -2.1023394E+00 | -6.6090427E+00 | 3.8918095E+00 |
| 4 | -2.0633418 | 1.4583878E+00 | -7.1311892E+00 | 1.3153565E+01 | -1.1532876E+01 | 2.7807564E+00 | 3.4181175E+00 | -5.573676E-02 | -4.3143887E+00 | -1.1820246E+00 | 4.1130515E+00 | -4.2767591E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.996 | mm | 0.00398 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1.091 | mm | 0.00436 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 1.196 | mm | 0.00478 | printed | Table 3 in text.md |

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
