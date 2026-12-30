# Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, fourth example

- lens: US10969694B2/table-9
- source: US10969694B2
- example: Tables 9 and 9A, design M534, in text.md
- type: lithography, lenses
- elements: 29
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
- Stop: surface 31.
- Aperture: numerical aperture 0.5. It is printed for the side of the image.
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.469595 |  |
| 2 | infinity | 31.531075 | air |  |
| 3 | 738.826552 | 9.999542 | 1.469595 | asphere |
| 4 | 273.842606 | 43.528505 | air |  |
| 5 | -202.242883 | 10 | 1.60659 |  |
| 6 | 954.772842 | 3.13027 | air |  |
| 7 | 661.016163 | 49.275966 | 1.498902 |  |
| 8 | -221.933141 | 0.997567 | air |  |
| 9 | 474.031651 | 45.46052 | 1.469595 | asphere |
| 10 | -306.541179 | 0.998941 | air |  |
| 11 | 273.151891 | 41.045201 | 1.498902 |  |
| 12 | -1012.396673 | 0.998509 | air |  |
| 13 | 198.609379 | 74.403117 | 1.498902 |  |
| 14 | 123.668405 | 32.746432 | air |  |
| 15 | -231.492451 | 9.997845 | 1.441484 |  |
| 16 | 96.187671 | 28.201624 | air |  |
| 17 | -454.950333 | 10 | 1.469595 |  |
| 18 | 167.119158 | 3.633424 | air | asphere |
| 19 | 195.697982 | 29.656069 | 1.60659 |  |
| 20 | -240.363488 | 66.300088 | air |  |
| 21 | -118.197952 | 10 | 1.469595 |  |
| 22 | 244.800727 | 33.098344 | air | asphere |
| 23 | -112.614434 | 10 | 1.469595 |  |
| 24 | 2005.609172 | 0.999136 | air | asphere |
| 25 | 580.553387 | 41.284616 | 1.441484 |  |
| 26 | -171.346115 | 0.998726 | air |  |
| 27 | 303.00545 | 48.757667 | 1.441484 |  |
| 28 | -291.552308 | 1 | air |  |
| 29 | 292.015627 | 51.074053 | 1.441484 |  |
| 30 | -263.630029 | 11.251456 | air |  |
| 31 | infinity | -10.210301 | air | aperture stop |
| 32 | -397.61041 | 10 | 1.469595 | asphere |
| 33 | 187.614126 | 6.338592 | air |  |
| 34 | 205.256118 | 60.237854 | 1.441484 |  |
| 35 | -195.586448 | 0.994698 | air |  |
| 36 | -218.132959 | 10 | 1.530196 |  |
| 37 | 217.261882 | 0.997367 | air |  |
| 38 | 202.704189 | 68.267975 | 1.441484 |  |
| 39 | -183.249952 | 0.995871 | air |  |
| 40 | -197.194868 | 10 | 1.530196 |  |
| 41 | 523.567957 | 0.995662 | air |  |
| 42 | 191.999505 | 69.896356 | 1.441484 |  |
| 43 | -266.324916 | 7.404262 | air |  |
| 44 | -231.208276 | 10 | 1.469595 |  |
| 45 | 1489.700472 | 0.997633 | air | asphere |
| 46 | 209.259994 | 50.993042 | 1.441484 |  |
| 47 | -635.886085 | 19.3592 | air |  |
| 48 | 131.761543 | 48.839873 | 1.441484 |  |
| 49 | -2458.82177 | 8.408337 | air |  |
| 50 | -598.449726 | 20.001881 | 1.60659 |  |
| 51 | 810.387978 | 20.174918 | air |  |
| 52 | 392.526819 | 10 | 1.469595 | asphere |
| 53 | 78.3543 | 2.147416 | air |  |
| 54 | 78.127753 | 36.225639 | 1.569035 |  |
| 55 | -270.398391 | 2.714763 | air |  |
| 56 | -216.462908 | 30.444902 | 1.469595 |  |
| 57 | 311.561755 | 5.685139 | air |  |
| 58 | infinity | 5 | 1.469595 |  |
| 59 | infinity | 12.000001 | air |  |

Materials with their indices at 405, 365 and 436 nm: SILUV 1.469595 / 1.47455 / 1.466705; LF5
1.60659 / 1.619262 / 1.59961; N-FK5 1.498902 / 1.504009 / 1.495918; CAFUV 1.441484 / 1.444913 /
1.439477; N-BK7 1.530196 / 1.53627 / 1.526668; LLF1 1.569035 / 1.57932 / 1.563301.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.292595E-08 | -1.473493E-12 | 4.108723E-17 | -1.441173E-21 | 4.164514E-26 |
| 9 | 0 | -2.141721E-08 | 2.692943E-13 | -8.365763E-18 | 1.430922E-22 | -3.600168E-27 |
| 18 | 0 | -1.049492E-07 | -8.703028E-13 | -4.473338E-16 | 4.950635E-20 | -1.204934E-23 |
| 22 | 0 | -5.765979E-08 | -7.652188E-12 | 1.83763E-16 | -1.2915E-19 | 1.225619E-23 |
| 24 | 0 | 1.784279E-08 | 3.143178E-12 | -8.459692E-17 | 1.203754E-20 | -1.296525E-24 |
| 32 | 0 | -4.497902E-08 | -1.736971E-13 | 5.334598E-18 | 1.280128E-22 | -1.898021E-26 |
| 45 | 0 | 3.320915E-08 | 6.082207E-13 | 6.008466E-19 | 2.080786E-23 | -2.19788E-26 |
| 52 | 0 | -7.566079E-08 | -4.656266E-13 | 3.360246E-16 | 1.977825E-20 | -1.153731E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "imaging scale of 4:1" |
| bf | paraxial image distance from the last surface |  | 12.000001 | mm | 0.003 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space at the full numerical aperture, points on the axis and 10, 15 and 21 mm from it
  are sharp to 0.012 waves rms or better at 405 nm after focusing.
- The first two surfaces of the table are planes without any glass between them; they are kept as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.5 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
