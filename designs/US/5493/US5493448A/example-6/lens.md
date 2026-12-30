# Zoom lens of plastic for a compact camera, 5 elements, 39.01 to 82.57 mm, f/4.4 to 6.8

- lens: US5493448A/example-6
- source: US5493448A
- example: Example 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.01 to 82.57
- f_number: 4.4 to 6.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens having weak front lens group". It
has 5 elements and 4 aspheric surfaces. The focal length is 39.01 to 82.57 mm at f/4.4 to 6.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 39.01 | 4.4 | 8.58 | 9.62 | 15.12946 |
| 2 | 60.02 | 6.3 | 7.24 | 3.38 | 38.26011 |
| 3 | 82.57 | 6.8 | 6.22 | 0.22 | 62.92177 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.45 | 2.08 | 1.5387 / 40.2 | element 1, asphere |
| 2 | -19.5 | d2 | air | asphere |
| 3 | 36.3 | 1.5 | 1.5949 / 30.7 | element 2 |
| 4 | 12.02 | 6.3 | 1.4938 / 56.9 | element 3 |
| 5 | -15.06 | d5 | air | asphere |
| 6 | -32.92 | 2.5 | 1.5949 / 30.7 | element 4 |
| 7 | -18.64 | 3.42 | air |  |
| 8 | -12.39 | 2 | 1.4938 / 56.9 | element 5, asphere |
| 9 | 42.68 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5413 | -4.986E-06 | 8.155E-07 | 1.223E-08 | 9.304E-11 | 7.065E-14 | -1.363E-14 |
| 2 | -0.2056 | 2.179E-05 | 9.499E-07 | 8.386E-09 | 1.231E-10 | 4.337E-13 | -1.015E-14 |
| 5 | -0.9713 | -7.737E-06 | -2.031E-07 | -5.159E-10 | 4.186E-12 | 3.886E-14 | -2.251E-15 |
| 8 | -0.7335 | 1.409E-05 | -6.753E-08 | -2.022E-10 | -4.991E-12 | -1.114E-14 | 6.112E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.01 | mm | 0.156 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 60.02 | mm | 0.24 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 82.57 | mm | 0.33 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 15.14 | mm | 0.1 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38.27 | mm | 0.1 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 63.02 | mm | 0.11 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eighth-order coefficient of surface 1 is printed as 1.223E-68. Read as 1.223E-08; with it the
  light on the axis is sharp.
- The first element is nearly without power and corrects the picture. All elements are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
