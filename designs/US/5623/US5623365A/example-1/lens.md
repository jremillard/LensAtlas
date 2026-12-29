# Lithography lens for 248 nm, 5 times smaller, NA 0.48

- lens: US5623365A/example-1
- source: US5623365A
- example: Example 1, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: fused silica
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.48
- object_field_mm: 180.0
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for the exposure machines that print computer chips, by Olympus, from the patent
"Diffractive optical element for use within a projection lens system". All parts are lenses, and one
of them is a diffractive element: a flat plate with fine rings that act as a lens. It takes over
work that would need more lenses or aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at 248 nm, the wavelength of the laser, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 120.0115 from surface 1.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Numerical aperture at the object 0.096.
- Field: image heights up to 18.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -161.715 | 10 | SiO2 |  |
| 2 | -199.952 | 0.1 | air |  |
| 3 | 340.968 | 10 | SiO2 |  |
| 4 | 142.471 | 11.075 | air |  |
| 5 | 354.193 | 10 | SiO2 |  |
| 6 | 176.097 | 12.704 | air |  |
| 7 | 1212.997 | 18.058 | SiO2 |  |
| 8 | -256.398 | 0.1 | air |  |
| 9 | 203.59 | 20.354 | SiO2 |  |
| 10 | -1353.068 | 0.1 | air |  |
| 11 | 175.77 | 27.036 | SiO2 |  |
| 12 | -251.16 | 0.1 | air |  |
| 13 | 1001.806 | 10 | SiO2 |  |
| 14 | 72.058 | 23.31 | air |  |
| 15 | -164.443 | 10 | SiO2 |  |
| 16 | 121.239 | 34.141 | air |  |
| 17 | 374.728 | 10 | SiO2 |  |
| 18 | 204.012 | 37.747 | air |  |
| 19 | 178.226 | 19.926 | SiO2 |  |
| 20 | -384.487 | 0.1 | air |  |
| 21 | 537.059 | 11.469 | SiO2 |  |
| 22 | -923.608 | 0.1 | air |  |
| 23 | 254.543 | 10 | SiO2 |  |
| 24 | 147.932 | 23.858 | air |  |
| 25 | -103.925 | 10 | SiO2 |  |
| 26 | 336.922 | 51.251 | air |  |
| 27 | 29381.534 | 17.922 | SiO2 |  |
| 28 | -291.819 | 14.167 | air |  |
| 29 | 674.998 | 32.585 | SiO2 |  |
| 30 | -203.019 | 0.1 | air |  |
| 31 | infinity | 10 | SiO2 | plate that carries the diffractive rings |
| 32 | infinity | 0 | air |  |
| 33 | 27904300 | 0 | 10001 | diffractive layer, asphere |
| 34 | infinity | 0.1 | air |  |
| 35 | 439.333 | 30.382 | SiO2 |  |
| 36 | -262.348 | 0.1 | air |  |
| 37 | 109.366 | 30.642 | SiO2 |  |
| 38 | 319.908 | 7.633 | air |  |
| 39 | 186.858 | 41.685 | SiO2 |  |
| 40 | 56.28 | 13.586 | air |  |
| 41 | 124.936 | 10 | SiO2 |  |
| 42 | 72.744 | 0.1 | air |  |
| 43 | 56.018 | 13.034 | SiO2 |  |
| 44 | 70.161 | 29.956 | air |  |
| 45 | 77.762 | 10 | SiO2 |  |
| 46 | 51.774 | 0.313 | air |  |
| 47 | 46.306 | 20.929 | SiO2 |  |
| 48 | -173.472 | 3.236 | air |  |
| 49 | -102.641 | 10 | SiO2 |  |
| 50 | -308.947 | 12.00074 | air |  |

Index at 248 nm, as printed: SiO2 (fused silica) 1.508379. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 33 | -1 | -2.73103E-12 | -1.50751E-17 | -2.53992E-22 | -1.91297E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | heading of the example |
| na_image | numerical aperture at the image | axis | 0.48 |  | 0.0048 | printed | heading of the example |
| track | distance from the object to the paraxial image |  | 800 | mm | 0.05 | printed | heading of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a layer without thickness and with
  the index 10001. At 248 nm that does the same as the rings.
- Object distance: the patent prints the distance from mask to wafer, 800 mm, and the magnification.
  Both fit only one object distance, about 120 mm, and an image distance of 12.0 mm.
- With NA 0.48 the light on the axis meets within 0.1 wavelengths, so the whole table is right.
- Conic constant: printed as k = -1. The surface is so flat that it makes no difference, so K is
  written as -1 as printed.
- The patent has its glass, quartz, at the index 1.508379.
- The table was read by an AI from the text of the patent and traced before it was taken.
