# Dot projector lens, 2 lenses, 2.65 mm, NA 0.2

- lens: US10996433B2/example-4
- source: US10996433B2
- example: Example 4, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.65
- half_field_deg: 10.8
- numerical_aperture: 0.2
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
- Stop: surface 5.
- Numerical aperture at the object 0.2.
- Half field: 10.8 degrees.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.7496 | 0.4559 | 1.53 / 55.8 | asphere |
| 2 | -0.9698 | 0.9468 | air | asphere |
| 3 | -4.2262 | 1.3 | 1.53 / 55.8 | asphere |
| 4 | -1.3123 | 0.05 | air | asphere |
| 5 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.1226 | 7.4576E-01 | 8.2269E-01 | -5.6806E-01 | -1.4221E-01 |
| 2 | -2.4927 | 3.4599E-01 | 8.2827E-01 | -3.3316E-01 | 1.1853E+00 |
| 3 | 2.2344 | 9.0238E-02 | -1.1208E-01 | 8.6073E-02 | -2.3359E-02 |
| 4 | -0.3827 | 1.0819E-02 | -5.1419E-03 | 3.8858E-04 | 9.7104E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.65 | mm | 0.034 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 0.0000 as distance from the stop to the image. The light leaves the lens nearly
  parallel, so no image distance is given here.
- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.016 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.5355, 1.5348) the difference is -0.038 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
