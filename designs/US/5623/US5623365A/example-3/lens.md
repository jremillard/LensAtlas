# Lithography lens for 248 nm, 5 times smaller, NA 0.6

- lens: US5623365A/example-3
- source: US5623365A
- example: Example 3, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: fused silica
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- object_field_mm: 120.0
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

- Object at a distance of 120.0165 from surface 1.
- Stop: not given in the text. Use surface 25. No expected value depends on it.
- Numerical aperture at the object 0.12.
- Field: image heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7183.426 | 12.036 | SiO2 |  |
| 2 | -277.966 | 0.1 | air |  |
| 3 | 1753.436 | 10 | SiO2 |  |
| 4 | 133.116 | 20.892 | air |  |
| 5 | -129.156 | 10 | SiO2 |  |
| 6 | 246.617 | 51.556 | air |  |
| 7 | 1186.05 | 26.334 | SiO2 |  |
| 8 | -180.123 | 0.1 | air |  |
| 9 | 281.287 | 27.319 | SiO2 |  |
| 10 | -367.991 | 0.1 | air |  |
| 11 | 171.041 | 26.232 | SiO2 |  |
| 12 | -1814.658 | 0.1 | air |  |
| 13 | 83.495 | 10 | SiO2 |  |
| 14 | 68.446 | 31.84 | air |  |
| 15 | -400.118 | 10 | SiO2 |  |
| 16 | 78.082 | 18.004 | air |  |
| 17 | -14254.367 | 10 | SiO2 |  |
| 18 | 227.084 | 11.187 | air |  |
| 19 | 142.747 | 25.105 | SiO2 |  |
| 20 | -220.789 | 0.1 | air |  |
| 21 | -17980.404 | 12.758 | SiO2 |  |
| 22 | -253.596 | 11.366 | air |  |
| 23 | -2838.911 | 10 | SiO2 |  |
| 24 | 155.055 | 8.134 | air |  |
| 25 | infinity | 10 | SiO2 | plate that carries the diffractive rings |
| 26 | infinity | 0 | air |  |
| 27 | 15417700 | 0 | 10001 | diffractive layer, asphere |
| 28 | infinity | 8.135 | air |  |
| 29 | -153.87 | 10 | SiO2 |  |
| 30 | 187.267 | 44.249 | air |  |
| 31 | -477.781 | 46.399 | SiO2 |  |
| 32 | -200.35 | 1.458 | air |  |
| 33 | -1841.575 | 32.478 | SiO2 |  |
| 34 | -136.949 | 0.1 | air |  |
| 35 | 219.727 | 26.348 | SiO2 |  |
| 36 | -1006.903 | 0.1 | air |  |
| 37 | 94.856 | 28.649 | SiO2 |  |
| 38 | 189.397 | 0.1 | air |  |
| 39 | 106.287 | 26.252 | SiO2 |  |
| 40 | 52.251 | 6.996 | air |  |
| 41 | 60.567 | 10 | SiO2 |  |
| 42 | 50.025 | 0.1 | air |  |
| 43 | 46.763 | 14.474 | SiO2 |  |
| 44 | 49.969 | 17.818 | air |  |
| 45 | 59.808 | 10 | SiO2 |  |
| 46 | 38.583 | 0.1 | air |  |
| 47 | 35.807 | 20.164 | SiO2 |  |
| 48 | 956.425 | 2.817 | air |  |
| 49 | -141.699 | 8 | SiO2 |  |
| 50 | -377.416 | 12.00038 | air |  |

Index at 248 nm, as printed: SiO2 (fused silica) 1.508379. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | -1 | -1.227E-11 | -4.93739E-16 | 4.35829E-21 | 1.22769E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | heading of the example |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | heading of the example |
| track | distance from the object to the paraxial image |  | 800 | mm | 0.05 | printed | heading of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the light on the axis is sharp, but the blur at the edge of the field is about 30 um.
  No single misprint was found that explains it.
- The diffractive surface is written the way of the patent: as a layer without thickness and with
  the index 10001. At 248 nm that does the same as the rings.
- Object distance: the patent prints the distance from mask to wafer, 800 mm, and the magnification.
  Both fit only one object distance, about 120 mm, and an image distance of 12.0 mm.
- With NA 0.6 the light on the axis meets within 0.1 wavelengths, so the whole table is right.
- Conic constant: printed as k = -1. The surface is so flat that it makes no difference, so K is
  written as -1 as printed.
- The patent has its glass, quartz, at the index 1.508379.
- The table was read by an AI from the text of the patent and traced before it was taken.
