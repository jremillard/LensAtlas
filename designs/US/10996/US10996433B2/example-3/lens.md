# Dot projector lens, 2 lenses, 3.35 mm, NA 0.2

- lens: US10996433B2/example-3
- source: US10996433B2
- example: Example 3, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.35
- half_field_deg: 8.5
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

- Object at a distance of 2.0187 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.2.
- Half field: 8.5 degrees.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.1016 | 0.4017 | 1.53 / 55.8 | asphere |
| 2 | -1.4775 | 0.05 | air | asphere |
| 3 | -49.76 | 1.0431 | 1.53 / 55.8 | asphere |
| 4 | -1.6166 | 0.05 | air | asphere |
| 5 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -2.2671E-01 | 8.6171E-02 |
| 2 | 0 | -3.5722E-02 | 7.453E-02 |
| 3 | 0 | 5.5129E-02 | -2.441E-02 |
| 4 | 0 | 1.4254E-02 | 4.9197E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.044 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 0.0000 as distance from the stop to the image. The light leaves the lens nearly
  parallel, so no image distance is given here.
- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.030 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.5261, 1.5265) the difference is -0.006 mm.
- The picture is less sharp at the edge of the field than in examples 1 and 4: the light from one
  point is spread by about 2.6 mrad there.
- The table was read by an AI from the text of the patent and traced before it was taken.
