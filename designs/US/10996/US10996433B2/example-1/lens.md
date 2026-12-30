# Dot projector lens, 2 lenses, 3.19 mm, NA 0.2

- lens: US10996433B2/example-1
- source: US10996433B2
- example: Example 1, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.19
- half_field_deg: 8.9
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

- Object at a distance of 1.9745 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.2.
- Half field: 8.9 degrees.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.4634 | 0.5679 | 1.53 / 55.8 | asphere |
| 2 | -6.1509 | 0.05 | air | asphere |
| 3 | -9.8778 | 0.9076 | 1.53 / 55.8 | asphere |
| 4 | -1.3962 | 0.05 | air | asphere |
| 5 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.2124 | -3.1511E-01 | -4.7845E-01 | 1.1704E+00 | -3.5529E+00 | 3.1022E+00 |
| 2 | -3.9909 | -1.9839E-01 | 2.7878E-02 | -1.0343E-01 | 7.7254E-02 | -7.2984E-03 |
| 3 | 5 | -4.5669E-03 | 8.2476E-02 | -8.0116E-02 | 5.1704E-02 | -1.854E-02 |
| 4 | -0.4633 | 1.6442E-02 | 1.4075E-02 | 2.1974E-02 | -1.2275E-02 | -7.8684E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.041 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 0.0000 as distance from the stop to the image. The light leaves the lens nearly
  parallel, so no image distance is given here.
- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.026 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.5344, 1.5350) the difference is -0.056 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
