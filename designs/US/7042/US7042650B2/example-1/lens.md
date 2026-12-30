# Zoom lens, 6 elements, 6 to 17.3 mm, f/2.95 to 3.85

- lens: US7042650B2/example-1
- source: US7042650B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.3
- f_number: 2.95 to 3.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 5
aspheric surfaces. The focal length is 6 to 17.3 mm at f/2.95 to 3.85. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d7 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6 | 2.95 | 24.034 | 2.226 | 3.541 | 0.9992591 |
| 2 | 12 | 3.56 | 8.365 | 6.979 | 6.756 | 0.9992778 |
| 3 | 17.3 | 3.85 | 2.022 | 7.757 | 10.687 | 0.9991803 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.355 | 1.2 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 9.499 | d2 | air | asphere |
| 3 | infinity | 1 | air | stop |
| 4 | 7.102 | 2.62 | 1.73713 / 52.17 | element 2 |
| 5 | -15.425 | 0.65 | air |  |
| 6 | -10.502 | 0.8 | 1.5834 / 30.23 | element 3 |
| 7 | 8.528 | d7 | air | asphere |
| 8 | 19.538 | 2.405 | 1.82498 / 42.31 | element 4 |
| 9 | -25.473 | d9 | air |  |
| 10 | -91.207 | 0.8 | 1.84666 / 23.82 | element 5 |
| 11 | 5.726 | 0.1 | air |  |
| 12 | 5.594 | 3.625 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -10.505 | 1 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.458E-04 | 3.4138E-05 | -5.0023E-07 | 2.808E-09 |
| 2 | 0 | -9.7039E-04 | 2.8781E-05 | 4.3747E-07 | -1.4397E-08 |
| 7 | 0 | 8.5555E-04 | 3.5264E-05 | -2.4596E-06 | 1.5775E-07 |
| 12 | 0 | 3.2648E-05 | -9.5567E-05 | 3.523E-06 | -2.5253E-07 |
| 13 | 0 | 2.1988E-03 | -2.2925E-04 | 1.1804E-05 | -4.8219E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The radius of surface 6 is printed 10.502 without a minus sign. With -10.502 all three printed
  focal lengths fit exactly and the image stays in place; with +10.502 the lens has 3.0 mm instead
  of 6.0.
- The table was read by an AI from the text of the patent and traced before it was taken.
