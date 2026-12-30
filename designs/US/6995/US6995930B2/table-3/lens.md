# Lithography lens with a concave mirror, 193 nm, NA 1.1, table 3

- lens: US6995930B2/table-3
- source: US6995930B2
- example: Tables 3 and 4, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 1.1
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Carl Zeiss, from the patent
"Catadioptric projection objective with geometric beam splitting". The last lens touches the wafer.
All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 37.996305 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.275.
- Field: not given in the text.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | 1.56097018 |  |
| 3 | sphere | infinity | 0.5 | air |  |
| 4 | even asphere | 3088.17282 | 10 | 1.56097018 |  |
| 5 | sphere | infinity | 60 | air |  |
| 6 | sphere | infinity | 0 | air |  |
| 7 | sphere | infinity | 134.465366 | air |  |
| 8 | even asphere | 302.601867 | 34.401664 | 1.56097018 |  |
| 9 | sphere | 705.234819 | 68.979243 | air |  |
| 10 | sphere | 251.382127 | 33.175965 | 1.56097018 |  |
| 11 | even asphere | 426.058169 | 289.332591 | air |  |
| 12 | sphere | -260.112697 | 20 | 1.56097018 |  |
| 13 | even asphere | -572.625245 | 42.216988 | air |  |
| 14 | sphere | -171.019518 | 20 | 1.56097018 |  |
| 15 | sphere | -855.924382 | 37.063295 | air |  |
| 16 | sphere | infinity | 0 | air |  |
| 17 | sphere | -264.447259 | -37.063295 | mirror | concave mirror |
| 18 | sphere | -855.924382 | -20 | 1.56097018 |  |
| 19 | sphere | -171.019518 | -42.216988 | air |  |
| 20 | even asphere | -572.625245 | -20 | 1.56097018 |  |
| 21 | sphere | -260.112697 | -289.332591 | air |  |
| 22 | even asphere | 426.058169 | -33.175965 | 1.56097018 |  |
| 23 | sphere | 251.382127 | -68.979243 | air |  |
| 24 | sphere | 705.234819 | -34.401664 | 1.56097018 |  |
| 25 | even asphere | 302.601867 | -148.236577 | air |  |
| 26 | sphere | infinity | -76.228794 | air |  |
| 27 | sphere | infinity | 0 | air |  |
| 28 | sphere | infinity | -201.841415 | air |  |
| 29 | even asphere | -1761.166817 | -50.475596 | 1.56097018 |  |
| 30 | sphere | 358.244969 | -284.608494 | air |  |
| 31 | even asphere | -303.934833 | -35 | 1.56097018 |  |
| 32 | sphere | -509.53353 | -7.170752 | air |  |
| 33 | even asphere | -370.904878 | -20.000366 | 1.56097018 |  |
| 34 | sphere | -211.313761 | -62.331548 | air |  |
| 35 | even asphere | -290.910582 | -56.153178 | 1.56097018 |  |
| 36 | sphere | 1106.757797 | -68.197851 | air |  |
| 37 | sphere | 178.11746 | -59.999881 | 1.56097018 |  |
| 38 | sphere | 214.351289 | 12.84922 | air |  |
| 39 | sphere | infinity | -24.486144 | air | stop |
| 40 | even asphere | -277.046273 | -63.368104 | 1.56097018 |  |
| 41 | sphere | 757.891281 | -0.999992 | air |  |
| 42 | sphere | -127.447162 | -72.144248 | 1.56097018 |  |
| 43 | even asphere | -316.261462 | -0.099994 | air |  |
| 44 | sphere | -137.334842 | -47.277234 | 1.56097018 |  |
| 45 | even asphere | -210.414165 | -0.999989 | air |  |
| 46 | sphere | -110.455126 | -44.071322 | 1.56097018 |  |
| 47 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.17E-08 | -5.58E-14 | -6.44E-18 | -4.47E-23 | -7.31E-27 | 3.72E-32 |
| 8 | 0 | 7.1E-10 | 1.16E-14 | 8.33E-19 | -4.54E-23 | 1.09E-27 | -1.31E-33 |
| 11 | 0 | 4.43E-09 | -4.74E-14 | 1.4E-18 | -5.27E-24 | -6.31E-28 | 2.42E-32 |
| 13 | 0 | -7.25E-09 | 2.48E-14 | 1.28E-20 | -1.12E-22 | 8.33E-27 | -1.64E-31 |
| 20 | 0 | -7.25E-09 | 2.48E-14 | 1.28E-20 | -1.12E-22 | 8.33E-27 | -1.64E-31 |
| 22 | 0 | 4.43E-09 | -4.74E-14 | 1.4E-18 | -5.27E-24 | -6.31E-28 | 2.42E-32 |
| 25 | 0 | 7.1E-10 | 1.16E-14 | 8.33E-19 | -4.54E-23 | 1.09E-27 | -1.31E-33 |
| 29 | 0 | -2.55E-10 | 6.17E-14 | 6.21E-20 | -2.57E-23 | 4.83E-28 | 1.36E-33 |
| 31 | 0 | -9.67E-09 | 7.64E-13 | -1.96E-17 | 7.03E-22 | -1.82E-26 | -1.31E-31 |
| 33 | 0 | 3.12E-08 | -1.51E-12 | 2.25E-17 | 8.5E-23 | -1.19E-26 | 6.28E-31 |
| 35 | 0 | -9.65E-09 | 6.13E-13 | -8.81E-18 | -3.92E-23 | 5.57E-27 | -8.11E-32 |
| 40 | 0 | 7.8E-09 | -1.23E-13 | 3.25E-19 | 6.27E-25 | 3.07E-27 | -5.63E-32 |
| 43 | 0 | -3.26E-08 | 5.62E-13 | -4.68E-17 | 1.11E-20 | -6.32E-25 | 8.86E-30 |
| 45 | 0 | -8.42E-08 | -1.69E-11 | 1.72E-16 | -5.74E-19 | 7.64E-23 | -1.33E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 1.1. The one at the object is
  calculated with the magnification.
- Object distance: not printed. 37.9963 is calculated from the printed image distance. The
  magnification is then 0.25000, as printed.
- Image: it lies on the flat back of the last lens (working distance 0, solid immersion). The last
  row is therefore this lens.
- Numerical aperture: not printed for this embodiment. 1.1 follows from the printed half diameters
  of the first plate (74.869) and of the image (16): the light leaves the mask at an angle with the
  sine 0.275.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Stop: the text puts it at the thin lens with negative power behind the mirrors. Surface 39 is the
  plane without glass there.
- With NA 1.1 the path difference on the axis is 12 wavelengths. The aspheric terms are printed with
  three digits only, which explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
