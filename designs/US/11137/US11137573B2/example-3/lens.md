# Dot projector lens, 3 lenses, 3.56 mm

- lens: US11137573B2/example-3
- source: US11137573B2
- example: Example 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.56
- half_field_deg: 8.1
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
- Half field: 8.1 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.7964 | 0.4769 | 1.49 / 81.6 | asphere |
| 2 | -2.6464 | 0.5683 | air | asphere |
| 3 | -0.5054 | 0.3 | 1.53 / 55.9 | asphere |
| 4 | -1.2815 | 0.6815 | air | asphere |
| 5 | 11.8828 | 0.9234 | 1.53 / 55.9 | asphere |
| 6 | -1.3944 | 0.05 | air | asphere |
| 7 | infinity | 500 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 49.6518 | 8.1772E-01 | 1.9586E-01 | -1.269E+00 | 4.482E+00 | -8.6822E+00 | 1.218E+01 | -7.676E+00 |
| 2 | -17.3605 | 4.8126E-01 | 1.8981E-01 | -1.3418E+00 | 8.9492E+00 | -4.2799E+01 | 1.1981E+02 | -1.556E+02 |
| 3 | -1.348 | 8.0382E-02 | -3.3871E+00 | 2.0978E+00 | 1.9198E+00 | -9.5609E+01 | 3.4126E+02 | -7.014E+02 |
| 4 | -5.0963 | 2.5353E-01 | -9.7331E-01 | 1.0812E+00 | 1.7342E+00 | -8.0399E+00 | 1.2775E+01 | -7.2752E+00 |
| 5 | 48.901 | -1.508E-02 | -5.473E-02 | 9.7142E-02 | -1.1644E-01 | 8.8297E-02 | -3.615E-02 | 6.059E-03 |
| 6 | -2.1235 | -7.982E-02 | 6.12E-03 | -5.87E-03 | 3.227E-03 | -4.82E-03 | 2.827E-03 | -6E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.046 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.004 mm closer to
  the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.4911, 1.5261, 1.5262) the difference is +0.026 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
