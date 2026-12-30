# Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 2

- lens: US6157498A/table-3
- source: US6157498A
- example: Tables 3 and 4, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Dual-imaging optical system". A first part with a concave mirror, passed twice, makes a picture in
between. The second part, of lenses only, focuses it on the wafer. Lenses of quartz and calcium
fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 48.
- Numerical aperture at the object 0.15.
- Field: object heights up to 72.
- Image: surface 67, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 30 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | sphere | infinity | 80.009 | air |  |
| 5 | sphere | infinity | 0 | air |  |
| 6 | sphere | infinity | 21.110201 | air |  |
| 7 | sphere | 1363.11994 | 36 | 1.50138 |  |
| 8 | sphere | -404.99434 | 279.630676 | air |  |
| 9 | sphere | 1408.9335 | 13.5 | 1.56019 |  |
| 10 | sphere | 376.6577 | 116.466055 | air |  |
| 11 | sphere | 906.81981 | 27 | 1.56019 |  |
| 12 | sphere | -1332.26491 | 154.962803 | air |  |
| 13 | sphere | infinity | 175.635036 | air |  |
| 14 | sphere | -249.08892 | 13.5 | 1.56019 |  |
| 15 | sphere | -3128.27181 | 63 | air |  |
| 16 | sphere | -401.41197 | -63 | mirror | concave mirror |
| 17 | sphere | -3128.27181 | -13.5 | 1.56019 |  |
| 18 | sphere | -249.08892 | -175.635036 | air |  |
| 19 | sphere | infinity | -154.962803 | air |  |
| 20 | sphere | -1332.26491 | -27 | 1.56019 |  |
| 21 | sphere | 906.81981 | -116.466055 | air |  |
| 22 | sphere | 376.6577 | -13.5 | 1.56019 |  |
| 23 | sphere | 1408.9335 | -279.630076 | air |  |
| 24 | sphere | -404.99434 | -36 | 1.50138 |  |
| 25 | sphere | 1363.11994 | -21.110201 | air |  |
| 26 | even asphere | infinity | 0 | mirror | plane mirror |
| 27 | sphere | infinity | 0 | air |  |
| 28 | sphere | infinity | 0 | air |  |
| 29 | sphere | infinity | 0 | air |  |
| 30 | sphere | infinity | 0 | air |  |
| 31 | sphere | infinity | 130 | air |  |
| 32 | sphere | 2229.03311 | 24 | 1.56019 |  |
| 33 | sphere | 408.22661 | 3 | air |  |
| 34 | sphere | 569.14187 | 27 | 1.50138 |  |
| 35 | sphere | -444.32289 | 4.5 | air |  |
| 36 | sphere | 1784.92158 | 21.6 | 1.56019 |  |
| 37 | sphere | -2577.16606 | 10.722977 | air |  |
| 38 | sphere | -343.44849 | 21.6 | 1.56019 |  |
| 39 | sphere | 1202.96387 | 12.859591 | air |  |
| 40 | sphere | 1625.87851 | 47 | 1.50138 |  |
| 41 | sphere | -195.20517 | 2.412834 | air |  |
| 42 | sphere | -193.18029 | 31.5 | 1.56019 |  |
| 43 | sphere | -1287.21632 | 0.1 | air |  |
| 44 | sphere | 730.56017 | 31.5 | 1.50138 |  |
| 45 | sphere | -2127.69381 | 556.238917 | air |  |
| 46 | sphere | 2508.51186 | 36 | 1.56019 |  |
| 47 | sphere | -1178.02445 | 162.01254 | air |  |
| 48 | sphere | infinity | 39.867585 | air | stop |
| 49 | sphere | 303.62383 | 27 | 1.56019 |  |
| 50 | sphere | 440.67155 | 1.134 | air |  |
| 51 | sphere | 249.11054 | 45 | 1.50138 |  |
| 52 | sphere | 3674.25611 | 17.045914 | air |  |
| 53 | sphere | -543.69897 | 75.04859 | 1.56019 |  |
| 54 | sphere | -781.60219 | 0.461446 | air |  |
| 55 | sphere | 611.86734 | 29.284957 | 1.50138 |  |
| 56 | sphere | -4354.55637 | 0.330733 | air |  |
| 57 | sphere | 142.52792 | 62.831346 | 1.56019 |  |
| 58 | sphere | 128.33358 | 13.206846 | air |  |
| 59 | sphere | 142.57235 | 40.662754 | 1.56019 |  |
| 60 | sphere | 754.18207 | 3.78 | air |  |
| 61 | sphere | -1327.11593 | 20.412 | 1.56019 |  |
| 62 | sphere | 531.69413 | 1.727935 | air |  |
| 63 | sphere | 375.03771 | 28.020164 | 1.56019 |  |
| 64 | sphere | 779.50239 | 2.026905 | air |  |
| 65 | sphere | 283.45101 | 25.490979 | 1.56019 |  |
| 66 | sphere | 4863.26742 | 15 | air |  |
| 67 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.4 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | 0 | -1.62401E-11 | -1.17682E-16 | -1.23567E-20 | 2.74232E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: 72 mm on the mask is printed for embodiment 1.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight,
  without the angles.
- With NA 0.6 the path difference on the axis is 0.064 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Look again: the blur grows from 1 micrometer on the axis to about 4 at the edge of the field. A
  term of the aspheric plane mirror may be misprinted. No single change was found that proves it.
