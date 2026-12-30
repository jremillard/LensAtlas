# Dot projector lens, 4 lenses, 4.5 mm

- lens: US10969565B2/example-2
- source: US10969565B2
- example: Example 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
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

- Object at a distance of 0.5 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8636 | 0.5569 | 1.63 / 20.4 | asphere |
| 2 | 7.4739 | 0.5059 | air | asphere |
| 3 | -0.8767 | 0.22 | 1.63 / 20.4 | asphere |
| 4 | 0.9064 | 0.5288 | air | asphere |
| 5 | -0.9557 | 0.3593 | 1.53 / 55.9 | asphere |
| 6 | -0.8464 | 0.03 | air | asphere |
| 7 | -1.822 | 0.6193 | 1.75 / 49.3 | asphere |
| 8 | -1.1131 | -0.2412 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.7619 | 8.0505E-01 | -4.6397E+00 | 2.241E+01 | -5.7501E+01 | 6.0022E+01 | 1.3993E+01 | -5.6479E+01 |
| 2 | 32.9459 | 4.0667E-01 | -5.2418E+00 | 4.3291E+01 | -2.4489E+02 | 7.6653E+02 | -1.2375E+03 | 8.0725E+02 |
| 3 | 2.2313 | -6.241E-02 | -3.5615E+01 | 8.5155E+02 | -1.2697E+04 | 1.0081E+05 | -3.6719E+05 | 4.9109E+05 |
| 4 | 3.166 | 5.6913E-01 | -2.4765E+01 | 9.0322E+02 | -1.9548E+04 | 2.3017E+05 | -1.3869E+06 | 3.4008E+06 |
| 5 | -1.4757 | -1.1151E-01 | 3.6489E+00 | -6.7726E+01 | 6.7578E+02 | -3.5458E+03 | 9.2598E+03 | -9.2559E+03 |
| 6 | -0.2478 | -1.3269E-01 | 5.7543E+00 | -7.3179E+01 | 4.1421E+02 | -1.1769E+03 | 1.5811E+03 | -7.5435E+02 |
| 7 | 3.5218 | -2.358E-02 | 2.2522E+00 | -2.7978E+01 | 1.4827E+02 | -3.9351E+02 | 5.0908E+02 | -2.534E+02 |
| 8 | 0.1311 | 1.3259E-02 | -1.876E-01 | 1.5473E+00 | -6.4581E+00 | 1.4063E+01 | -1.5225E+01 | 6.4491E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.058 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.030 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.6304, 1.6347, 1.5264, 1.7536) the difference is -0.032 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
