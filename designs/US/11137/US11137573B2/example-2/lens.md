# Dot projector lens, 3 lenses, 3.6 mm

- lens: US11137573B2/example-2
- source: US11137573B2
- example: Example 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.6
- half_field_deg: 8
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

- Object at a distance of 0.55 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Half field: 8 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.0467 | 0.4065 | 1.49 / 81.6 | asphere |
| 2 | -1.5944 | 0.6656 | air | asphere |
| 3 | -0.5372 | 0.2925 | 1.53 / 55.9 | asphere |
| 4 | -1.5431 | 0.7374 | air | asphere |
| 5 | 8.8505 | 0.848 | 1.53 / 55.9 | asphere |
| 6 | -1.422 | 0.05 | air | asphere |
| 7 | infinity | 500 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -34.357 | 6.8351E-01 | 5.2701E-01 | -1.0157E+00 | 3.6591E-01 | 1.4452E+00 |
| 2 | -5.1083 | 2.9371E-01 | 2.5816E-01 | -5.711E-02 | -1.5555E+00 | 3.495E+00 |
| 3 | -1.3695 | -5.199E-02 | -2.1888E+00 | 8.0976E-01 | -5.2364E+00 | -2.288E-02 |
| 4 | -5.6461 | 2.2615E-01 | -7.2416E-01 | 7.8852E-01 | -1.364E-02 | 1.4131E-02 |
| 5 | 26.0634 | -3.434E-02 | -5.01E-03 | -3.81E-03 | 4.771E-03 | -1.03E-03 |
| 6 | -2.1499 | -7.815E-02 | 8.924E-03 | -9.27E-03 | 1.496E-03 | -6.8E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.047 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.004 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.4907, 1.5264, 1.5254) the difference is +0.034 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
