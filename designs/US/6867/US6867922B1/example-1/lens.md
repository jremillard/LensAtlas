# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 1

- lens: US6867922B1/example-1
- source: US6867922B1
- example: Numerical Example 1, FIG. 1, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: calcium fluoride, fused silica, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 6 aspheric surfaces correct the rest, so 17 lenses are enough. The lenses are of quartz glass
and calcium fluoride, which keeps the colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: CaF2 1.5014 and SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70 from surface 1.
- Stop: 92.1 behind surface 22, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7563.434 | 11 | CaF2 |  |
| 2 | 251.917 | 17.2 | air |  |
| 3 | -2311.851 | 38.351 | SiO2 |  |
| 4 | -271.421 | 7.945 | air |  |
| 5 | 334.3 | 33.453 | SiO2 |  |
| 6 | -219.013 | 1 | air |  |
| 7 | 173.82 | 17.822 | SiO2 |  |
| 8 | 472.228 | 1 | air |  |
| 9 | 166.425 | 20.537 | CaF2 |  |
| 10 | 92.001 | 26.942 | air | asphere |
| 11 | -492.808 | 47 | SiO2 |  |
| 12 | 539.947 | 53.772 | air | asphere |
| 13 | -87.519 | 11 | SiO2 |  |
| 14 | 183.967 | 23.005 | air |  |
| 15 | -92.489 | 11 | SiO2 |  |
| 16 | -1991.709 | 38.78 | air |  |
| 17 | 5589.217 | 33.16 | SiO2 |  |
| 18 | -210.728 | 1 | air |  |
| 19 | 19670.824 | 26.317 | CaF2 |  |
| 20 | -278.596 | 1 | air | asphere |
| 21 | 459.32 | 42.261 | CaF2 |  |
| 22 | -419.941 | 199.293 | air |  |
| 23 | 262.924 | 28.089 | CaF2 | asphere |
| 24 | 1496.662 | 37.244 | air |  |
| 25 | 202.338 | 31.685 | CaF2 | asphere |
| 26 | 1192.437 | 1 | air |  |
| 27 | 194.38 | 27.82 | CaF2 |  |
| 28 | 605.386 | 6.888 | air |  |
| 29 | 170.01 | 29.602 | SiO2 |  |
| 30 | 243.002 | 8.981 | air |  |
| 31 | 196.503 | 18.733 | SiO2 |  |
| 32 | 141.592 | 27.827 | air |  |
| 33 | 205.568 | 13.49 | SiO2 | asphere |
| 34 | 405.138 | 35.803 | air |  |

CaF2 is calcium fluoride with the index 1.5014; SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | -0.07924169 | -3.355354E-08 | -8.165025E-12 | -1.282327E-15 | -3.015911E-19 | 1.508201E-23 | -1.215145E-26 |
| 12 | 0 | -2.702105E-08 | 8.731564E-12 | 1.171736E-15 | 5.51459E-19 | -1.037663E-22 | 3.178927E-26 |
| 20 | -0.1689089 | 2.282695E-08 | 2.768267E-13 | 4.557746E-19 | -7.785683E-23 | 6.124503E-28 | 3.667262E-32 |
| 23 | 0.001549976 | -3.48819E-09 | -5.892913E-13 | 6.390236E-18 | -3.718856E-22 | 8.770095E-27 | -1.683943E-31 |
| 25 | -0.07080562 | -2.442717E-08 | 1.674842E-13 | -5.964801E-18 | 1.311802E-22 | -1.028257E-26 | 1.440202E-32 |
| 33 | -0.6457308 | 5.11413E-08 | 1.559426E-11 | -1.398483E-15 | 5.6071E-19 | -1.18128E-22 | 1.258543E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 35.803 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 92.1 mm behind surface 22, so the stop is taken there.
- Correction: the radius of surface 16 is printed as -1191.709; with -1991.709 magnification and
  length are exactly as printed. For surface 33 the constant C is printed without its minus sign
  (1.398483E-15).
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- Rays from the edge of the picture: at the full aperture they meet within 1 micrometers (rms). The
  rounding of the table gives less than 0.1, so a small misprint may be left in an aspheric
  constant. No single digit explains it for sure.
- The table was read by an AI from the text of the patent and traced before it was taken.
