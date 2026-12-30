# Zoom lens, 6 elements, 5.6 to 21.3 mm, f/2.95 to 4.61

- lens: US7042650B2/example-7
- source: US7042650B2
- example: Example 7 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 21.3
- f_number: 2.95 to 4.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 6
aspheric surfaces. The focal length is 5.6 to 21.3 mm at f/2.95 to 4.61. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 5.6 | 2.95 | 27.719 | 1 | 1.001113 |
| 2 | 16.1 | 4.07 | 4.808 | 12.25 | 1.001824 |
| 3 | 21.3 | 4.61 | 1.846 | 17.785 | 1.001346 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.24 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 8.469 | d2 | air | asphere |
| 3 | 8.794 | 2.582 | 1.74754 / 51.81 | element 2 |
| 4 | -25.73 | 0.6 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | -42.662 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 7 | 17.339 | 8.811 | air | asphere |
| 8 | 18.677 | 2.126 | 1.78578 / 46.8 | element 4 |
| 9 | -72.376 | d9 | air |  |
| 10 | 21.04 | 0.8 | 1.7985 / 22.6 | element 5 |
| 11 | 6.402 | 0.115 | air |  |
| 12 | 5.787 | 3.146 | 1.5251 / 56.38 | element 6, asphere |
| 13 | 69.497 | 1 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.2293E-04 | 2.2312E-05 | -2.6635E-07 | 9.6658E-10 |
| 2 | 0 | -9.2271E-04 | 1.0117E-05 | 5.9055E-07 | -1.3036E-08 |
| 6 | 0 | -6.8242E-04 | 4.2598E-05 | -3.668E-06 | 1.8704E-07 |
| 7 | 0 | -3.2785E-04 | 6.3607E-05 | -5.5179E-06 | 2.8183E-07 |
| 12 | 0 | 5.7448E-04 | -2.8415E-04 | 2.625E-05 | -1.1729E-06 |
| 13 | 0 | 2.6346E-03 | -4.3696E-04 | 3.3701E-05 | -1.2629E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.0224 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 16.1 | mm | 0.0644 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 21.3 | mm | 0.0852 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The glass N3 is printed beside surface 5. It belongs to surface 6, as in the other examples: then
  all three printed focal lengths fit and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
