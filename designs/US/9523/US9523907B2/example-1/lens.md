# Projection zoom lens, 20 elements, -12.483 mm, f/2.795 to 3.06

- lens: US9523907B2/example-1
- source: US9523907B2
- example: Example 1, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: -12.483
- f_number: 2.795 to 3.06
- half_field_deg: 46.204
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom optical system and image projection apparatus
having the same". It has 20 elements with 4 aspheric surfaces. The focal length is -12.483 mm at
f/2.795 to 3.06, with a half field of 46.204 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 32.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d17 | d23 | d38 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | -12.483 | 2.795 | 46.204 | 15.684 | 28.135 | 0.5 | 1204 |
| 2 | not given | 3.06 | not given | 23.479 | 5.17 | 15.671 | 1204 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.421 | 2.8 | 1.487 / 70.23 | asphere |
| 2 | 19.992 | 5.666 | air |  |
| 3 | 19.569 | 2.108 | 1.762 / 26.52 | asphere |
| 4 | 16.853 | 10.545 | air |  |
| 5 | -41.019 | 0.7 | 1.487 / 70.23 |  |
| 6 | 27.431 | 3 | air |  |
| 7 | 37.089 | 7.337 | 1.835 / 42.73 |  |
| 8 | -36.653 | 18.634 | air |  |
| 9 | 135.681 | 3.877 | 1.713 / 53.87 |  |
| 10 | -12 | 0.7 | 1.762 / 26.52 |  |
| 11 | -42.605 | 7.154 | air |  |
| 12 | 116.771 | 0.852 | 1.755 / 27.51 |  |
| 13 | 32.429 | 1.948 | air |  |
| 14 | 104.561 | 3.798 | 1.755 / 52.32 |  |
| 15 | -38.697 | 16.077 | air |  |
| 16 | 57.511 | 4.761 | 1.651 / 56.16 |  |
| 17 | -659.653 | d17 | air |  |
| 18 | 50.095 | 7.248 | 1.762 / 26.52 |  |
| 19 | -158.093 | 11.488 | air |  |
| 20 | -31.977 | 0.926 | 1.808 / 22.76 |  |
| 21 | -834.341 | 4.775 | air |  |
| 22 | -95.142 | 8.048 | 1.762 / 26.52 |  |
| 23 | -37.231 | d23 | air |  |
| 24 | 86.306 | 5.158 | 1.8 / 42.22 | asphere |
| 25 | -191.918 | 13.629 | air |  |
| 26 | 26.547 | 3.954 | 1.788 / 47.37 |  |
| 27 | 57.698 | 0.664 | air |  |
| 28 | 18.469 | 6.737 | 1.651 / 56.16 |  |
| 29 | 95.036 | 0.5 | air |  |
| 30 | 63.454 | 1.727 | 1.808 / 22.76 |  |
| 31 | 10.685 | 5.754 | air |  |
| 32 | infinity | 5.432 | air | stop |
| 33 | -10.153 | 1.182 | 1.808 / 22.76 |  |
| 34 | -91.353 | 3.438 | air |  |
| 35 | -31.916 | 5.3 | 1.816 / 46.62 |  |
| 36 | -20.608 | 3.243 | air |  |
| 37 | -218.589 | 6.521 | 1.772 / 49.6 |  |
| 38 | -23.497 | d38 | air | asphere |
| 39 | 52.135 | 4.241 | 1.772 / 49.6 |  |
| 40 | 361.07 | 40 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.3292E-05 | -7.0158E-08 | 1.2068E-10 | -9.9806E-14 |
| 3 | 0 | -3.9589E-05 | 6.3132E-09 | -1.4512E-10 | 3.0841E-13 |
| 24 | 0 | 6.5477E-07 | -2.6048E-10 | 1.0455E-13 | -2.2608E-16 |
| 38 | 0 | 3.1938E-06 | 4.8112E-09 | 2.5426E-12 | 3.283E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -12.483 | mm | 0.125 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a zoom ratio of 1.3. The lens makes an image of the display between its two
  parts, so the focal length is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
