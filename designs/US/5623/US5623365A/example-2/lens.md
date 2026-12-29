# Lithography lens for 248 nm, 5 times smaller, NA 0.48

- lens: US5623365A/example-2
- source: US5623365A
- example: Example 2, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere, even asphere
- materials: fused silica
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.48
- object_field_mm: 165.0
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

- Object at a distance of 120.0038 from surface 1.
- Stop: not given in the text. Use surface 25. No expected value depends on it.
- Numerical aperture at the object 0.096.
- Field: image heights up to 16.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -158.037 | 10 | SiO2 |  |
| 2 | -195.978 | 0.1 | air |  |
| 3 | 418.017 | 10 | SiO2 |  |
| 4 | 150.691 | 10.66 | air |  |
| 5 | 593.972 | 10 | SiO2 |  |
| 6 | 184.051 | 18.792 | air |  |
| 7 | 1355.015 | 15.227 | SiO2 |  |
| 8 | -312.234 | 0.1 | air |  |
| 9 | 283.224 | 14.666 | SiO2 |  |
| 10 | -26521.348 | 0.1 | air |  |
| 11 | 193.354 | 26.735 | SiO2 |  |
| 12 | -226.777 | 0.1 | air |  |
| 13 | 227.211 | 17.701 | SiO2 |  |
| 14 | 82.978 | 19.646 | air |  |
| 15 | -206.1 | 33.573 | SiO2 |  |
| 16 | 97.028 | 15.098 | air |  |
| 17 | -176.795 | 10 | SiO2 |  |
| 18 | -444.638 | 36.711 | air |  |
| 19 | 986.849 | 15.336 | SiO2 |  |
| 20 | -202.844 | 12.149 | air |  |
| 21 | 94.405 | 14.535 | SiO2 |  |
| 22 | 90.169 | 33.58 | air |  |
| 23 | -86.788 | 19.011 | SiO2 |  |
| 24 | -313.565 | 36.723 | air |  |
| 25 | infinity | 10 | SiO2 | plate that carries the diffractive rings |
| 26 | infinity | 0 | air |  |
| 27 | 25264000 | 0 | 10001 | diffractive layer, asphere |
| 28 | infinity | 4.489 | air |  |
| 29 | -2416.732 | 22.039 | SiO2 |  |
| 30 | -213.149 | 3.841 | air |  |
| 31 | 2712.715 | 33.65 | SiO2 |  |
| 32 | -166.291 | 0.1 | air |  |
| 33 | 265.058 | 25.092 | SiO2 |  |
| 34 | -898.699 | 2.169 | air |  |
| 35 | 131.586 | 25.03 | SiO2 |  |
| 36 | 456.448 | 4.724 | air |  |
| 37 | 135.521 | 30.512 | SiO2 |  |
| 38 | 60.945 | 15.469 | air |  |
| 39 | 153.381 | 10 | SiO2 |  |
| 40 | 83.658 | 0.1 | air |  |
| 41 | 59.07 | 12.582 | SiO2 |  |
| 42 | 69.362 | 40.454 | air |  |
| 43 | 88.193 | 12.159 | SiO2 |  |
| 44 | 53.372 | 0.109 | air |  |
| 45 | 46.865 | 21.483 | SiO2 |  |
| 46 | -214.592 | 3.453 | air |  |
| 47 | -110.371 | 10 | SiO2 |  |
| 48 | -372.046 | 11.99951 | air |  |

Index at 248 nm, as printed: SiO2 (fused silica) 1.508379. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | -1 | -5.11751E-12 | 8.54374E-17 | -1.44876E-21 | -2.04374E-27 |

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
