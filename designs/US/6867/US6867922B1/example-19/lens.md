# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 19

- lens: US6867922B1/example-19
- source: US6867922B1
- example: Numerical Example 19, FIG. 58, in text.md
- type: lithography, lenses
- elements: 14
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 8 aspheric surfaces correct the rest, so 14 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 159.91 from surface 1.
- Stop: 53.5 behind surface 18, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1426.235 | 13.395 | SiO2 | asphere |
| 2 | -18646.845 | 1 | air | asphere |
| 3 | 234.396 | 26.952 | SiO2 |  |
| 4 | -1043.49 | 1 | air |  |
| 5 | 132.015 | 29.134 | SiO2 |  |
| 6 | 695.945 | 36.199 | air |  |
| 7 | -2151.684 | 8 | SiO2 |  |
| 8 | 119.308 | 40.946 | air | asphere |
| 9 | infinity | 10.001 | SiO2 | asphere |
| 10 | 139.306 | 32.296 | air | asphere |
| 11 | -64.778 | 7.5 | SiO2 |  |
| 12 | 358.861 | 59.331 | air |  |
| 13 | 1808.193 | 43.533 | SiO2 |  |
| 14 | -190.795 | 1 | air |  |
| 15 | -12637.113 | 27.113 | SiO2 |  |
| 16 | -309.272 | 2.989 | air | asphere |
| 17 | 329.502 | 39.999 | SiO2 |  |
| 18 | 361.11 | 99.711 | air |  |
| 19 | 422.259 | 45.89 | SiO2 |  |
| 20 | -1020.802 | 95.132 | air |  |
| 21 | 213.405 | 42.491 | SiO2 | asphere |
| 22 | 22708.67 | 1 | air |  |
| 23 | 152.762 | 43.718 | SiO2 |  |
| 24 | 713.753 | 23.81 | air |  |
| 25 | -1740.329 | 10 | SiO2 |  |
| 26 | 272.427 | 1 | air |  |
| 27 | 214.892 | 33.772 | SiO2 | asphere |
| 28 | 1651.406 | 63.178 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.655433E-09 | -9.761116E-13 | -5.760406E-17 | -8.900881E-21 | 6.01889E-25 | 1.2266E-28 | -4.790467E-33 |
| 2 | 0 | -6.971343E-08 | 1.596973E-12 | -1.156489E-16 | -6.146567E-21 | 3.857142E-25 | 1.130926E-28 | -3.918967E-33 |
| 8 | 2.062997 | 3.046348E-07 | -2.473855E-11 | -1.369273E-15 | -2.096578E-18 | 5.848018E-22 | -2.847819E-25 | -6.295862E-31 |
| 9 | 0 | -1.273407E-07 | -5.39202E-11 | 2.383841E-14 | -4.688497E-18 | -3.461126E-22 | -1.331753E-25 | 9.443424E-30 |
| 10 | -5.185475 | -1.153426E-07 | -6.068909E-11 | 2.95814E-14 | -4.936248E-18 | -1.811705E-22 | -9.26087E-26 | 5.901073E-29 |
| 16 | 0.1483773 | 1.529142E-08 | 2.653064E-13 | -1.610087E-18 | 1.839705E-22 | -2.145983E-26 | 1.090597E-30 | -2.080577E-35 |
| 21 | 0.05505534 | -1.395115E-08 | -3.478119E-13 | -9.176869E-18 | 7.786648E-23 | -1.742447E-26 | 6.151744E-31 | -1.381606E-35 |
| 27 | 0 | -2.915211E-08 | 4.0969E-12 | 1.642705E-16 | -1.898429E-20 | -9.051554E-26 | 1.7446E-28 | -1.0468521E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 63.178 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 53.5 mm behind surface 18, so the stop is taken there.
- Correction: for surface 2 the constant F is printed as 1.130926e-128, which is 1.130926E-28.
- Correction: for surface 27 the constant G is printed as 1.144600E-28; 1.744600E-28 is used. The
  path difference falls from 2.6 waves to 0.02.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
