# Dot projector lens, 4 lenses, 4.49 mm

- lens: US10969565B2/example-3
- source: US10969565B2
- example: Example 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.49
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Zhejiang Sunny Optical, from the patent "Projection
lens assembly". It throws the pattern of a flat laser chip on the scene for depth sensing. The table
starts at the laser chip; the light leaves the lens nearly parallel. All lens faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength of the laser, near 0.94 um. The Abbe number is the
  printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.49 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8353 | 0.553 | 1.63 / 20.4 | asphere |
| 2 | 4.2803 | 0.6475 | air | asphere |
| 3 | -0.6368 | 0.22 | 1.63 / 20.4 | asphere |
| 4 | 1.301 | 0.4514 | air | asphere |
| 5 | -2.4454 | 0.3875 | 1.62 / 23.5 | asphere |
| 6 | -1.579 | 0.035 | air | asphere |
| 7 | -1.8471 | 0.5456 | 1.76 / 49.6 | asphere |
| 8 | -1.0145 | -0.3776 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2288 | 2.1828E-01 | -8.4239E-01 | 2.0193E+00 | -2.0745E+00 | 6.7952E-01 | 0 | 0 |
| 2 | 0 | -3.2E-16 | 4.65E-25 | -2.7E-34 | 8.01E-44 | -1.3E-53 | 1.02E-63 | -3.3E-74 |
| 3 | 0 | -7.8373E-01 | 1.3882E+01 | -2.9568E+02 | 2.3124E+03 | -6.9984E+03 | 9.225E+03 | -4.4563E+03 |
| 4 | -2.7217 | 1.5988E+00 | -2.7821E+00 | 2.512E+01 | -6.4877E+01 | 7.1942E+01 | -3.6901E+01 | 7.2038E+00 |
| 5 | -60 | -2.7637E-01 | 8.4123E-01 | -4.849E-01 | 1.3481E-01 | -1.993E-02 | 1.506E-03 | -4.6E-05 |
| 6 | 3.1659 | -3.7548E-01 | -1.9231E+00 | 1.7355E+01 | -5.8802E+01 | 1.1541E+02 | -1.1717E+02 | 4.613E+01 |
| 7 | 3.7759 | -4.2447E-01 | -8.0749E-01 | 7.5516E+00 | -1.5598E+01 | 6.5587E+00 | 2.6534E+01 | -3.0344E+01 |
| 8 | -0.6658 | -8.869E-02 | -4.65E-02 | 2.537E-02 | -1.6914E-01 | 6.8726E-01 | -1.2376E+00 | 9.0872E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.49 | mm | 0.058 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.086 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6344, 1.6301, 1.6161, 1.7595) the difference is -0.046 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
