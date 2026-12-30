# Projection lens, 6 elements, 1 mm

- lens: US9285564B2/example-2
- source: US9285564B2
- example: Example 2, in text.md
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
apparatus". It has 6 elements with 4 aspheric surfaces. The focal length is 1 mm.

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
| 1 | 43.504 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.884 | 0.05 | air | asphere |
| 3 | 0.66 | 0.27 | 1.8467 / 23.8 |  |
| 4 | 1.381 | 0.23 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | -0.417 | 0.05 | 1.7847 / 26.3 |  |
| 7 | 1.36 | 0.43 | 1.6516 / 58.5 |  |
| 8 | -0.755 | 0.01 | air |  |
| 9 | 2.642 | 0.34 | 1.7725 / 49.6 |  |
| 10 | -1.496 | 0.01 | air |  |
| 11 | 4.054 | 0.22 | 1.491 / 57.6 | asphere |
| 12 | -2.699 | 0.26 | air | asphere |
| 13 | infinity | 1.49 | 1.8467 / 23.8 | plane plate |
| 14 | infinity | 0.08 | 1.5163 / 64.1 | plane plate |
| 15 | infinity | 0.01706169 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.3142E+00 | -4.3386E+00 | 2.7167E+00 | -3.5988E-02 | -1.1532E+00 | -4.7941E-01 | 1.0746E+00 |
| 2 | 0 | 2.1512E+00 | -1.7147E+00 | -3.0047E+00 | 7.0391E-01 | 1.1936E+00 | -2.0729E-01 | -2.8116E+00 |
| 11 | 0 | 4.956E-02 | -3.6276E-01 | 3.5599E-01 | -1.1875E-01 | -1.808E-01 | -1.0866E-01 | 5.6967E-02 |
| 12 | 0 | 2.8145E-01 | -5.6175E-01 | 5.0825E-01 | 7.4405E-02 | -2.9603E-01 | -1.3837E-01 | 9.571E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.015 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1.5 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
