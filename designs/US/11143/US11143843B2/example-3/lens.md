# Dot projector lens, 2 lenses, 3.2 mm, NA 0.2

- lens: US11143843B2/example-3
- source: US11143843B2
- example: Example 3, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.2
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

- Object at a distance of 0.55 from surface 1.
- Stop: 0.05 behind surface 4, as printed in the patent.
- Numerical aperture at the object 0.2.
- Half field: 8.9 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9442 | 1.1414 | 1.79 / 24.1 | asphere |
| 2 | 0.7524 | 0.5309 | air | asphere |
| 3 | -2.1099 | 1.2277 | 1.53 / 55.8 | asphere |
| 4 | -0.8889 | 1000.05 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1478 | -5.491E-02 | 7.1496E-03 | -4.8775E-01 | 4.6674E-01 | 2.228E+00 | -7.884E+00 | 6.5804E+00 |
| 2 | 0.7262 | 5.7693E-01 | 7.5933E-01 | 1.7444E+01 | -1.977E+02 | 1.6471E+03 | -4.8654E+03 | 2.1756E+03 |
| 3 | 15.498 | 1.7187E-03 | 1.8159E-01 | 5.0055E-01 | -1.0146E+00 | 2.9928E+01 | -9.7953E+01 | 3.1718E+02 |
| 4 | -0.0863 | 2.3711E-02 | 1.8801E-02 | 6.6387E-02 | -1.7402E-01 | 4.7586E-01 | -4.8873E-01 | 2.6749E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.042 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.028 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.7918, 1.5257) the difference is +0.016 mm.
- The table has no line for the stop. The other examples of the patent have it 0.05 behind surface 4, and
  the printed distance of 1000.05 to the scene contains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
