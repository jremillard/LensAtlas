# Dot projector lens, 3 lenses, 3.64 mm

- lens: US11137573B2/example-7
- source: US11137573B2
- example: Example 7, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.64
- half_field_deg: 7.9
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
- Half field: 7.9 degrees.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8035 | 0.6699 | 1.53 / 55.8 | asphere |
| 2 | 1.5399 | 0.5479 | air | asphere |
| 3 | -2.6077 | 0.3937 | 1.53 / 55.8 | asphere |
| 4 | 70.0519 | 0.3828 | air | asphere |
| 5 | -2.9204 | 0.9558 | 1.81 / 37.3 | asphere |
| 6 | -1.3616 | 0.05 | air | asphere |
| 7 | infinity | 500 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.9587 | 8.0618E-01 | -7.5892E-01 | 1.9544E+00 | -2.8636E+00 | 3.1036E+00 | -1.7204E+01 | 2.7633E+01 |
| 2 | -6.4175 | 8.9737E-01 | -2.051E-02 | 6.1155E+00 | -4.161E+01 | 3.0605E+02 | -1.095E+03 | 1.3164E+03 |
| 3 | -47.0005 | -1.7417E-01 | -1.4934E-01 | -5.2188E+00 | 4.2122E+01 | -1.9097E+02 | 4.6483E+02 | -4.9756E+02 |
| 4 | -99 | 4.6213E-01 | -1.3016E+00 | 2.4156E+00 | -2.5912E+00 | 7.9924E-01 | 6.0891E-01 | -3.4623E-01 |
| 5 | -24.4065 | -8.94E-03 | -1.7E-04 | 4.5942E-02 | -1.939E-02 | -1.884E-02 | 1.0944E-02 | -1.78E-03 |
| 6 | -0.016 | 1.4138E-02 | 3.5E-04 | 3.498E-03 | 2.828E-03 | -1.38E-03 | 8.03E-04 | 4.97E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.047 | printed | Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A14 of surface 6 is printed as 8.0300E+04. With 8.0300E-04 the lens is sharp
  over the whole field; the number as printed is impossible.
- The patent prints the indices with two decimals only. They are kept as printed. For that reason
  focal lengths are up to 1 % off and the lens is sharpest with the light source 0.062 mm farther
  from the first surface than printed. With indices calculated from the printed focal lengths of the
  single lenses (1.5260, 1.5261, 1.8133) the difference is +0.028 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
