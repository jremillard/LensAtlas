# Lithography lens for 248 nm, NA 0.65, 5 times smaller, example 11

- lens: US6867922B1/example-11
- source: US6867922B1
- example: Numerical Example 11, FIG. 31, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.65
- wavelength_um: 0.248
- reading: AI

## Description

A five times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 5 aspheric surfaces correct the rest, so 24 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248 nm, the wavelength of the patent: SiO2 1.5085.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 100 from surface 1.
- Stop: 47.1 behind surface 32, calculated.
- Numerical aperture at the object 0.13.
- Field: image heights up to 15.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 649.023 | 13.5 | SiO2 |  |
| 2 | 361.369 | 6.186 | air |  |
| 3 | 546.492 | 26.671 | SiO2 |  |
| 4 | -431.31 | 1 | air |  |
| 5 | 359.52 | 26.096 | SiO2 |  |
| 6 | -820.769 | 1 | air |  |
| 7 | 225.399 | 26.802 | SiO2 |  |
| 8 | -8079.599 | 1 | air |  |
| 9 | 182.351 | 11.501 | SiO2 |  |
| 10 | 106.062 | 34.137 | air |  |
| 11 | -381.425 | 12.568 | SiO2 |  |
| 12 | -204.664 | 6.416 | air | asphere |
| 13 | -865.043 | 9 | SiO2 | asphere |
| 14 | 160.025 | 38.823 | air |  |
| 15 | -155.689 | 9 | SiO2 |  |
| 16 | 173.836 | 25.571 | air |  |
| 17 | -132.366 | 10 | SiO2 |  |
| 18 | 285.824 | 45.894 | air |  |
| 19 | -825.232 | 23.754 | SiO2 |  |
| 20 | -232.487 | 1 | air |  |
| 21 | 2752.665 | 44.004 | SiO2 |  |
| 22 | -201.176 | 1 | air |  |
| 23 | -17158.009 | 26.677 | SiO2 |  |
| 24 | -371.311 | 1 | air |  |
| 25 | 236.005 | 45.827 | SiO2 |  |
| 26 | -936.533 | 1 | air |  |
| 27 | 409.539 | 20.925 | SiO2 |  |
| 28 | 4743.41 | 43.481 | air |  |
| 29 | -318.982 | 10.5 | SiO2 | asphere |
| 30 | 159.949 | 37.876 | air |  |
| 31 | -188.248 | 10.5 | SiO2 |  |
| 32 | 275.952 | 58.22 | air | asphere |
| 33 | -417.384 | 30.81 | SiO2 |  |
| 34 | -279.212 | 2.737 | air |  |
| 35 | 1910.775 | 30.56 | SiO2 |  |
| 36 | -315.325 | 1 | air |  |
| 37 | 599.552 | 38.938 | SiO2 |  |
| 38 | -356.838 | 14.606 | air |  |
| 39 | -226.758 | 23 | SiO2 |  |
| 40 | -336.419 | 1 | air |  |
| 41 | 296.645 | 40.976 | SiO2 |  |
| 42 | -1194.936 | 1 | air |  |
| 43 | 231.667 | 27.972 | SiO2 |  |
| 44 | 654.096 | 1 | air |  |
| 45 | 154.516 | 27.018 | SiO2 |  |
| 46 | 281.664 | 55.351 | air |  |
| 47 | 228.126 | 38.104 | SiO2 | asphere |
| 48 | 601.95 | 34.999 | air |  |

SiO2 is fused silica with the index 1.5085.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 0 | 2.721858E-08 | 4.440914E-12 | -8.681652E-16 | 1.0727E-19 | -1.000243E-23 | 5.03782E-28 |
| 13 | 0 | 2.261111E-08 | 5.977927E-12 | -5.548672E-16 | 3.420032E-20 | -4.415014E-25 | 0 |
| 29 | 0 | 5.769079E-09 | 2.101907E-12 | -7.945428E-17 | 1.130602E-21 | 0 | 0 |
| 32 | 0 | 3.262461E-09 | -9.342932E-14 | 5.248637E-18 | 1.913566E-21 | 0 | 0 |
| 47 | 0 | -1.593367E-08 | -4.300366E-12 | -1.64685E-16 | 1.952807E-20 | -6.144185E-25 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 34.999 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 47.1 mm behind surface 32, so the stop is taken there.
- Correction: for surface 47 the constant E is printed as -6.144185e-026. -6.144185E-25 is used.
  Rays from the middle to the edge of the picture then meet within 0.1 micrometers (rms) instead of
  4.7. The rounding of the table alone gives 0.02. On the axis nothing changes that could be seen.
- The line of the aspheric constants for surface 47 is numbered 41 in one of its two halves.
- The text names a length of 1000 mm in one place. The table prints 1100, and that is right.
- The last thickness is not printed. It is the printed length of 1100 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 31.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
