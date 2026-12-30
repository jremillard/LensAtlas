# Lithography lens of quartz glass for 248 nm, NA 0.82

- lens: US6912094B2/embodiment-2
- source: US6912094B2
- example: Second embodiment, Table 2, in text.md
- type: lithography, lenses
- elements: 22
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.82
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 22 lenses of fused silica and no
mirror. The beam is narrow at only one place and not at two, which makes the lens shorter and saves
glass. Four surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.4 nm, the wavelength of the patent: SiO2 1.50839.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60.533 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.205.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 456661.76 | 14.007 | SiO2 |  |
| 2 | 257.652 | 35.928 | air | asphere |
| 3 | -111.976 | 14 | SiO2 |  |
| 4 | -372.001 | 15.312 | air |  |
| 5 | -177.016 | 42.312 | SiO2 |  |
| 6 | -192.938 | 1 | air |  |
| 7 | -1457.639 | 36.216 | SiO2 |  |
| 8 | -267.611 | 1 | air |  |
| 9 | 1940.558 | 37.76 | SiO2 |  |
| 10 | -430.648 | 1 | air |  |
| 11 | 688.317 | 36.462 | SiO2 |  |
| 12 | -902.945 | 1 | air |  |
| 13 | 226.241 | 47.929 | SiO2 |  |
| 14 | 1191.278 | 1 | air |  |
| 15 | 248.626 | 35.812 | SiO2 |  |
| 16 | 1789.195 | 50.884 | air | asphere |
| 17 | -4234.706 | 18.811 | SiO2 |  |
| 18 | 123.779 | 31.361 | air |  |
| 19 | -463.315 | 14 | SiO2 |  |
| 20 | 210.723 | 97.502 | air |  |
| 21 | -115.19 | 17.865 | SiO2 |  |
| 22 | 3048.133 | 14.394 | air |  |
| 23 | -306.688 | 55.025 | SiO2 |  |
| 24 | 2288.537 | 12.262 | air | asphere |
| 25 | -3110.668 | 37.657 | SiO2 |  |
| 26 | -238.147 | 1 | air |  |
| 27 | 2784.239 | 49.533 | SiO2 |  |
| 28 | -261.06 | 1 | air |  |
| 29 | 301.548 | 50.456 | SiO2 |  |
| 30 | 2090.868 | 12.3 | air |  |
| 31 | infinity | 9.305 | air | stop |
| 32 | 9513.104 | 55.412 | SiO2 |  |
| 33 | 271.141 | 27.421 | air |  |
| 34 | 462.725 | 50.112 | SiO2 |  |
| 35 | -564.778 | 1 | air |  |
| 36 | -84302.567 | 34.086 | SiO2 |  |
| 37 | -509.897 | 1 | air |  |
| 38 | 200.575 | 46.481 | SiO2 |  |
| 39 | 648.269 | 1.007 | air |  |
| 40 | 169.53 | 35.871 | SiO2 |  |
| 41 | 279.942 | 8.224 | air | asphere |
| 42 | 146.299 | 54.467 | SiO2 |  |
| 43 | 469.601 | 7.273 | air |  |
| 44 | 5116.633 | 58.229 | SiO2 |  |
| 45 | 1153.136 | 10.25 | air |  |

SiO2 is fused silica with the index 1.50839.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.38125E-08 | 2.50879E-12 | -6.27999E-17 | 4.12928E-21 | -2.17575E-25 | 0 |
| 16 | 0 | 1.54761E-08 | -2.39312E-13 | 4.05575E-18 | -7.34673E-23 | 7.00382E-28 | 0 |
| 24 | 0 | 4.46673E-08 | -6.64292E-13 | -2.78075E-17 | 1.34132E-21 | -1.0565E-26 | -2.22069E-31 |
| 41 | 0 | -1.54863E-08 | -2.55751E-14 | 1.39035E-19 | -1.53962E-22 | -2.14246E-27 | 8.42244E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.82 |  | 0.0082 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10.25 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.82 at the image is printed. The one at the object is this times
  the magnification.
- Field: the image circle has a radius of 13.2 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
