# Projection lens, 6 elements, 1 mm

- lens: US9285564B2/example-3
- source: US9285564B2
- example: Example 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 6 elements with 2 aspheric surfaces. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 67.63 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -59.684 | 0.25 | 1.491 / 57.6 | asphere |
| 2 | 0.899 | 0.07 | air | asphere |
| 3 | 0.713 | 0.54 | 1.8467 / 23.8 |  |
| 4 | 1.084 | 0.08 | air |  |
| 5 | infinity | 0.14 | air | stop |
| 6 | -0.754 | 0.32 | 1.8467 / 23.8 |  |
| 7 | 2.068 | 0.39 | 1.744 / 44.8 |  |
| 8 | -0.943 | 0.01 | air |  |
| 9 | 4.951 | 0.23 | 1.623 / 58.2 |  |
| 10 | -1.959 | 0.01 | air |  |
| 11 | 1.546 | 0.24 | 1.623 / 58.2 |  |
| 12 | infinity | 0.19 | air |  |
| 13 | infinity | 1.49 | 1.8467 / 23.8 | plane plate |
| 14 | infinity | 0.08 | 1.5163 / 64.1 | plane plate |
| 15 | infinity | 0.004339862 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.994E+00 | -2.7765E+00 | 1.7066E+00 | 2.464E-01 | -8.7277E-01 | -3.6867E-01 | 1.1078E+00 |
| 2 | 0 | 2.553E+00 | -2.3843E+00 | 1.5331E+00 | 3.0269E+00 | 2.0982E+00 | 1.1223E-01 | -2.7085E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.015 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1.5 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
