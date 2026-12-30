# Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, third example

- lens: US10969694B2/table-6
- source: US10969694B2
- example: Tables 6 and 6A, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.5
- wavelength_um: 0.405
- reading: AI

## Description

A lens by Carl Zeiss SMT for exposing the coarser layers of computer chips with a mercury lamp, from
the patent "Projection lens, projection exposure apparatus and projection exposure method". It is
corrected for the lines at 365, 405 and 436 nm at the same time, so that nearly all the light of the
lamp can be used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1.
- Stop: surface 35.
- Aperture: numerical aperture 0.5. It is printed for the side of the image.
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.469595 |  |
| 2 | infinity | 13.722113 | air |  |
| 3 | -88089.103596 | 24.801749 | 1.569035 |  |
| 4 | -284.078028 | 5.879845 | air |  |
| 5 | -324.276413 | 10 | 1.469595 |  |
| 6 | 164.471863 | 119.93098 | air | asphere |
| 7 | 783.665848 | 49.595673 | 1.469595 | asphere |
| 8 | -261.980527 | 0.5 | air |  |
| 9 | 277.892422 | 46.14439 | 1.469595 |  |
| 10 | -933.052133 | 0.999273 | air |  |
| 11 | 235.0663 | 26.913485 | 1.569035 |  |
| 12 | 567.178136 | 0.999873 | air |  |
| 13 | 161.748721 | 36.593609 | 1.469595 |  |
| 14 | 1200.942967 | 8.14854 | air |  |
| 15 | -7125.311481 | 10 | 1.469595 | asphere |
| 16 | 76.630085 | 40.928588 | air |  |
| 17 | -280.223515 | 10 | 1.469595 |  |
| 18 | 149.972488 | 16.360169 | air | asphere |
| 19 | -552.378368 | 16.895913 | 1.569035 |  |
| 20 | -171.668434 | 25.426796 | air |  |
| 21 | -83.567201 | 10 | 1.469595 |  |
| 22 | 159.765616 | 63.525462 | air | asphere |
| 23 | -196.862683 | 21.612869 | 1.441484 |  |
| 24 | -137.24361 | 10.299271 | air |  |
| 25 | -4519.920765 | 42.539586 | 1.441484 |  |
| 26 | -160.492434 | 0.999669 | air |  |
| 27 | 796.546575 | 40.756607 | 1.441484 |  |
| 28 | -212.848898 | 0.998475 | air |  |
| 29 | -252.059497 | 9.999214 | 1.469595 | asphere |
| 30 | 189.935323 | 6.421712 | air |  |
| 31 | 211.064944 | 62.34008 | 1.441484 |  |
| 32 | -179.59318 | 1.96063 | air |  |
| 33 | -184.365402 | 10 | 1.569035 |  |
| 34 | -952.597178 | 18.614077 | air |  |
| 35 | infinity | -17.61476 | air | aperture stop |
| 36 | 415.446251 | 42.947226 | 1.441484 |  |
| 37 | -232.00909 | 0.998803 | air |  |
| 38 | -370.771731 | 10 | 1.530196 |  |
| 39 | 188.062339 | 3.731176 | air |  |
| 40 | 192.483627 | 62.919554 | 1.441484 |  |
| 41 | -201.054753 | 0.998436 | air |  |
| 42 | -254.124823 | 10 | 1.530196 |  |
| 43 | 415.051249 | 0.99907 | air |  |
| 44 | 176.480015 | 49.892076 | 1.441484 |  |
| 45 | -757.866622 | 16.36491 | air |  |
| 46 | -274.634617 | 10 | 1.469595 |  |
| 47 | 365.501402 | 0.999335 | air | asphere |
| 48 | 225.431085 | 39.807869 | 1.441484 |  |
| 49 | -985.166839 | 1.106539 | air |  |
| 50 | 248.505089 | 42.056104 | 1.441484 |  |
| 51 | -452.942535 | 15.575839 | air |  |
| 52 | 204.336719 | 29.262404 | 1.569035 |  |
| 53 | -1459.732793 | 5.542878 | air |  |
| 54 | -1211.9073 | 10 | 1.469595 | asphere |
| 55 | 79.584147 | 1.996835 | air |  |
| 56 | 77.816247 | 30.059958 | 1.569035 |  |
| 57 | 226.80799 | 10.677199 | air |  |
| 58 | -10989.163903 | 57.444347 | 1.469595 |  |
| 59 | -1890.769627 | 1.999291 | air |  |
| 60 | infinity | 5 | 1.469595 |  |
| 61 | infinity | 12 | air |  |

Materials with their indices at 405, 365 and 436 nm: SILUV 1.469595 / 1.47455 / 1.466705; LLF1
1.569035 / 1.57932 / 1.563301; CAFUV 1.441484 / 1.444913 / 1.439477; N-BK7 1.530196 / 1.53627 /
1.526668.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -9.182794E-08 | 6.884958E-13 | -5.077849E-17 | 9.302395E-22 | -4.390969E-26 |
| 7 | 0 | -6.568947E-09 | 1.277524E-13 | -4.325228E-18 | 2.450355E-23 | 0 |
| 15 | 0 | -7.898302E-09 | 1.286017E-12 | -9.282742E-17 | 9.513874E-21 | -3.470279E-25 |
| 18 | 0 | -1.878843E-07 | 2.50734E-12 | -3.644086E-16 | -3.481037E-20 | 1.845741E-23 |
| 22 | 0 | 3.835721E-08 | -1.911077E-11 | 1.07686E-16 | 1.486346E-19 | -9.20875E-24 |
| 29 | 0 | -3.932202E-09 | -3.235165E-13 | -1.490077E-17 | -6.784795E-22 | -1.190848E-26 |
| 47 | 0 | 4.088695E-08 | 3.957902E-13 | -4.413959E-18 | -6.329655E-22 | 5.966095E-27 |
| 54 | 0 | -4.510637E-08 | 4.931868E-13 | 2.908032E-17 | -3.767257E-21 | 5.908545E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "imaging scale of 4:1" |
| bf | paraxial image distance from the last surface |  | 12 | mm | 0.003 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space at the full numerical aperture, points on the axis and 10, 15 and 21 mm from it
  are sharp to 0.009 waves rms or better at 405 nm after focusing.
- The first two surfaces of the table are planes without any glass between them; they are kept as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.5 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
