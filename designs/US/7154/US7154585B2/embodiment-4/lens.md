# Lithography lens with a very wide field for 193 nm, NA 0.7

- lens: US7154585B2/embodiment-4
- source: US7154585B2
- example: Embodiment 4, Table 4, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 25 lenses of fused silica and no
mirror. It was made for a large image field, 42.2 mm across, so that a whole chip can be exposed at
once or in wide strips. Both sides are telecentric, and some surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.560326.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55.977 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.175.
- Field: image heights up to 21.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 236.375 | 36.708 | SiO2 |  |
| 2 | -1326.86 | 1 | air |  |
| 3 | 305.858 | 27.807 | SiO2 |  |
| 4 | -4988.92 | 1 | air |  |
| 5 | 478.298 | 13 | SiO2 |  |
| 6 | 216.036 | 3.877 | air | asphere |
| 7 | 246.432 | 13 | SiO2 |  |
| 8 | 142.617 | 42.514 | air |  |
| 9 | -176.904 | 13 | SiO2 |  |
| 10 | 212.782 | 47.102 | air |  |
| 11 | -134.266 | 13 | SiO2 |  |
| 12 | -276.22 | 1 | air |  |
| 13 | -312.207 | 13 | SiO2 | asphere |
| 14 | -305.626 | 13.453 | air |  |
| 15 | -3214.32 | 61.536 | SiO2 |  |
| 16 | -190.911 | 1.316 | air |  |
| 17 | -837.247 | 37.999 | SiO2 |  |
| 18 | -291.832 | 27.817 | air |  |
| 19 | 266.829 | 52.664 | SiO2 |  |
| 20 | 11121.12 | 1 | air |  |
| 21 | 200.702 | 52.406 | SiO2 |  |
| 22 | 2260.973 | 10.96 | air |  |
| 23 | 386.778 | 13.004 | SiO2 |  |
| 24 | 152.011 | 41.781 | air |  |
| 25 | -300.824 | 13 | SiO2 | asphere |
| 26 | 156.593 | 35.07 | air |  |
| 27 | -262.372 | 13.046 | SiO2 | asphere |
| 28 | 282.691 | 39.674 | air |  |
| 29 | -152.11 | 33.875 | SiO2 |  |
| 30 | -205.29 | 13 | air |  |
| 31 | -946.981 | 39.169 | SiO2 | asphere |
| 32 | -230.012 | 8 | air |  |
| 33 | infinity | 8.067 | air | stop |
| 34 | -1744.14 | 47.891 | SiO2 |  |
| 35 | -245.859 | 6.842 | air |  |
| 36 | 445.398 | 57.58 | SiO2 |  |
| 37 | -411.974 | 13 | air |  |
| 38 | -300 | 27 | SiO2 |  |
| 39 | -1310.39 | 1.038 | air |  |
| 40 | 629.495 | 46.394 | SiO2 |  |
| 41 | -1301.22 | 1.133 | air |  |
| 42 | 300 | 41.497 | SiO2 |  |
| 43 | 572.761 | 1.032 | air | asphere |
| 44 | 197.744 | 36.45 | SiO2 |  |
| 45 | 546.586 | 1 | air | asphere |
| 46 | 283.437 | 13 | SiO2 |  |
| 47 | 108.534 | 20.411 | air |  |
| 48 | 177.134 | 55.444 | SiO2 |  |
| 49 | 123.882 | 1 | air |  |
| 50 | 78.959 | 67.373 | SiO2 |  |
| 51 | 482.436 | 13.094 | air |  |

SiO2 is fused silica with the index 1.560326.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.9073E-08 | 2.7798E-14 | 4.48296E-18 | 1.42951E-21 | -2.00639E-25 |
| 13 | 0 | -2.34706E-08 | -3.09208E-13 | -9.17319E-18 | -1.959E-22 | -1.49005E-26 |
| 25 | 0 | -4.36112E-08 | 3.88626E-12 | -1.27775E-16 | 3.47307E-21 | -8.12555E-26 |
| 27 | 0 | -3.59877E-08 | -4.13098E-12 | 2.74168E-17 | -5.44566E-21 | -3.51659E-25 |
| 31 | 0 | -7.8188E-09 | 6.25582E-13 | -7.67116E-18 | 2.42844E-22 | -5.85103E-27 |
| 43 | 0 | -4.80511E-09 | -4.24626E-15 | -7.73379E-18 | -1.5671E-22 | 7.81612E-27 |
| 45 | 0 | -1.26619E-08 | 1.11075E-12 | -3.15462E-18 | -2.34952E-22 | 1.65E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 13.094 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 15 is printed as 3214.32. Only -3214.32 works, and the text
  calls this side concave.
- The text prints C8 twice for surface 45. The first of the two is C6.
- The whole length from reticle to wafer is 1250 mm, as printed.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest image height Y0 is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.07 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
