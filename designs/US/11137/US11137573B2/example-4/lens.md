# Dot projector lens, 3 lenses, 3.45 mm

- lens: US11137573B2/example-4
- source: US11137573B2
- example: Example 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.45
- half_field_deg: 8.3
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
- Half field: 8.3 degrees.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.4476 | 0.4746 | 1.74 / 51.2 | asphere |
| 2 | -1.2122 | 0.1445 | air | asphere |
| 3 | -1.754 | 0.3 | 1.53 / 55.9 | asphere |
| 4 | 0.9689 | 1.066 | air | asphere |
| 5 | -16.2639 | 0.9649 | 1.53 / 55.9 | asphere |
| 6 | -1.2465 | 0.05 | air | asphere |
| 7 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -96.9561 | 5.4916E-01 | -8.7336E-01 | 2.861E+00 | -2.8827E+00 | -1.6627E+00 | 1.5437E+01 | -1.5632E+01 |
| 2 | -2.0033 | 6.7383E-01 | -4.4333E+00 | 1.7415E+01 | -4.5964E+01 | 9.0242E+01 | -1.1229E+02 | 8.6482E+01 |
| 3 | 4.2615 | 1.4161E-01 | -9.0635E+00 | 4.8773E+01 | -1.4907E+02 | 2.5989E+02 | -1.2798E+02 | -1.8523E+02 |
| 4 | -0.2657 | -5.8094E-01 | -1.2946E+00 | 2.1553E+01 | -9.6196E+01 | 2.4807E+02 | -3.4695E+02 | 1.9469E+02 |
| 5 | 50 | -2.588E-02 | -2.585E-02 | 5.8756E-02 | -8.237E-02 | 8.0436E-02 | -4.194E-02 | 8.678E-03 |
| 6 | -0.2314 | 1.394E-03 | -4.36E-03 | 3.095E-03 | -2.98E-03 | 7.28E-04 | 1.75E-04 | -5.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.045 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.026 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.7412, 1.5274, 1.5262) the difference is +0.002 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
