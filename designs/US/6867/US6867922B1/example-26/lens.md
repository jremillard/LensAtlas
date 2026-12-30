# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 26

- lens: US6867922B1/example-26
- source: US6867922B1
- example: Numerical Example 26, FIG. 79, in text.md
- type: lithography, lenses
- elements: 17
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
and 7 aspheric surfaces correct the rest, so 17 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.4 from surface 1.
- Stop: surface 21.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.483 | SiO2 |  |
| 2 | -271.019 | 30.857 | air | asphere |
| 3 | -186.431 | 11 | SiO2 | asphere |
| 4 | 377.095 | 90.975 | air |  |
| 5 | infinity | 35.43 | SiO2 |  |
| 6 | -185 | 0.7 | air |  |
| 7 | 151.07 | 39.238 | SiO2 | asphere |
| 8 | 1525.179 | 108.989 | air |  |
| 9 | -184.857 | 11 | SiO2 |  |
| 10 | 158.888 | 22.082 | air |  |
| 11 | -115.966 | 11 | SiO2 | asphere |
| 12 | 200.996 | 49.352 | air |  |
| 13 | 1443.076 | 22.804 | SiO2 |  |
| 14 | -240 | 0.7 | air |  |
| 15 | 592.928 | 23.665 | SiO2 |  |
| 16 | -355.05 | 0.7 | air |  |
| 17 | 625.018 | 20.144 | SiO2 |  |
| 18 | -499.23 | 50 | air |  |
| 19 | -250 | 11 | SiO2 | asphere |
| 20 | 277.792 | 12.891 | air |  |
| 21 | infinity | 82.481 | air | diaphragm |
| 22 | -1590.684 | 20.499 | SiO2 |  |
| 23 | -351.242 | 0.7 | air |  |
| 24 | 404.653 | 33.976 | SiO2 |  |
| 25 | -683.152 | 9.822 | air | asphere |
| 26 | 209.688 | 43.949 | SiO2 |  |
| 27 | 6079.638 | 0.7 | air |  |
| 28 | 180 | 34.764 | SiO2 |  |
| 29 | 822.298 | 0.7 | air |  |
| 30 | 126.16 | 36.259 | SiO2 |  |
| 31 | 255.231 | 7.763 | air |  |
| 32 | 787.363 | 11 | SiO2 |  |
| 33 | 80 | 25.213 | air |  |
| 34 | 105.503 | 32.765 | SiO2 | asphere |
| 35 | 223.176 | 20.999 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.827721E-07 | 8.436255E-12 | -1.730566E-16 | -2.453104E-20 | 2.28913E-24 |
| 3 | 0 | -1.541073E-07 | 9.297673E-12 | 1.09275E-16 | -6.194075E-20 | 3.780862E-24 |
| 7 | 0 | -3.457815E-09 | -4.045005E-13 | 8.65208E-19 | 1.619763E-22 | -2.365878E-26 |
| 11 | 0 | -3.488911E-08 | 2.531397E-12 | 4.332109E-16 | 5.967441E-22 | 9.32188E-24 |
| 19 | 0 | -1.64597E-08 | 8.2804E-13 | 2.969915E-17 | -8.774617E-22 | -1.320677E-26 |
| 25 | 0 | 5.665653E-09 | 1.466511E-13 | 2.030552E-19 | 7.156711E-25 | 6.628893E-28 |
| 34 | 0 | -1.182366E-08 | -8.975848E-12 | -2.065253E-15 | -1.730388E-19 | -1.610493E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 20.999 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the stop.
- Correction: the distance behind surface 4 is printed as 90.375; with 90.975 magnification and
  length are exactly as printed.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Magnification, numerical aperture and length are printed in the text for this group of examples.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
