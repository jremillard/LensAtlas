# Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, first example

- lens: US10969694B2/table-2
- source: US10969694B2
- example: Tables 2 and 2A, design M557, in text.md
- type: lithography, lenses
- elements: 28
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
| 2 | infinity | 10.488214 | air |  |
| 3 | -3066.58898 | 22.49259 | 1.569035 |  |
| 4 | -301.851942 | 1.579616 | air |  |
| 5 | -373.563065 | 10 | 1.469595 |  |
| 6 | 194.039093 | 142.115106 | air | asphere |
| 7 | -1372.992013 | 37.210129 | 1.569035 |  |
| 8 | -255.045857 | 0.5 | air |  |
| 9 | 288.543105 | 50.184066 | 1.469595 |  |
| 10 | -657.477385 | 0.99682 | air |  |
| 11 | 135.554836 | 50.182456 | 1.469595 |  |
| 12 | 682.222453 | 0.999227 | air | asphere |
| 13 | 301.157852 | 15.567401 | 1.569035 |  |
| 14 | 424.615272 | 8.907724 | air |  |
| 15 | 712.903444 | 10 | 1.469595 | asphere |
| 16 | 77.410124 | 35.517374 | air |  |
| 17 | -2404.634835 | 10 | 1.469595 |  |
| 18 | 150.108851 | 47.428114 | air | asphere |
| 19 | -77.101931 | 10 | 1.469595 |  |
| 20 | 150.030483 | 54.102293 | air | asphere |
| 21 | -620.724447 | 41.257957 | 1.441484 |  |
| 22 | -119.247987 | 30.680085 | air |  |
| 23 | 327.458398 | 52.459389 | 1.441484 |  |
| 24 | -210.116733 | 0.998527 | air |  |
| 25 | -290.186224 | 9.998661 | 1.469595 | asphere |
| 26 | 217.560111 | 6.993915 | air |  |
| 27 | 249.928586 | 61.456926 | 1.441484 |  |
| 28 | -188.004673 | 1.96063 | air |  |
| 29 | -234.192516 | 10 | 1.60659 |  |
| 30 | -677.382127 | 0.998509 | air |  |
| 31 | 418.918086 | 45.351036 | 1.441484 |  |
| 32 | -218.207291 | 0.995405 | air |  |
| 33 | -259.625842 | 10 | 1.530196 |  |
| 34 | 185.890992 | 17.41967 | air |  |
| 35 | infinity | -16.163247 | air | aperture stop |
| 36 | 175.480435 | 59.683963 | 1.441484 |  |
| 37 | -208.385035 | 0.997407 | air |  |
| 38 | -233.843658 | 10 | 1.530196 |  |
| 39 | 317.971368 | 0.996606 | air |  |
| 40 | 170.659301 | 54.393032 | 1.441484 |  |
| 41 | -418.731762 | 14.011575 | air |  |
| 42 | -231.859939 | 10 | 1.469595 |  |
| 43 | 370.085048 | 0.996483 | air | asphere |
| 44 | 190.682107 | 49.052845 | 1.441484 |  |
| 45 | -584.264051 | 10.964524 | air |  |
| 46 | 209.648222 | 41.386413 | 1.441484 |  |
| 47 | -580.650786 | 0.998806 | air |  |
| 48 | 197.357516 | 26.186853 | 1.569035 |  |
| 49 | 1806.964362 | 14.549356 | air |  |
| 50 | -346.593645 | 10 | 1.469595 | asphere |
| 51 | 78.931585 | 1.99154 | air |  |
| 52 | 78.728491 | 34.825467 | 1.569035 |  |
| 53 | 607.396108 | 7.140922 | air |  |
| 54 | -2059.513172 | 59.658346 | 1.469595 |  |
| 55 | -720.426837 | 1.99801 | air |  |
| 56 | infinity | 5 | 1.469595 |  |
| 57 | infinity | 12.000001 | air |  |

Materials with their indices at 405, 365 and 436 nm: SILUV 1.469595 / 1.47455 / 1.466705; LLF1
1.569035 / 1.57932 / 1.563301; CAFUV 1.441484 / 1.444913 / 1.439477; LF5 1.60659 / 1.619262 /
1.59961; N-BK7 1.530196 / 1.53627 / 1.526668.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -6.863416E-08 | 4.859334E-13 | -2.057195E-17 | 3.201639E-22 | -2.523114E-27 |
| 12 | 0 | 8.098932E-09 | -9.636806E-13 | 1.116154E-16 | -3.04377E-21 | 1.215573E-25 |
| 15 | 0 | -4.473097E-08 | 1.795891E-12 | 3.95655E-16 | -2.247059E-20 | 1.011706E-24 |
| 18 | 0 | -1.158699E-07 | -2.269592E-12 | 1.016917E-15 | -2.021504E-19 | 7.925535E-23 |
| 20 | 0 | -5.706916E-08 | -5.778211E-12 | -6.537264E-16 | 1.389772E-19 | -6.4697E-24 |
| 25 | 0 | -1.47455E-08 | -3.284497E-13 | -1.122133E-17 | -1.223126E-21 | 5.753652E-27 |
| 43 | 0 | 3.968249E-08 | 7.644498E-13 | -5.449285E-18 | -1.405063E-22 | -4.941869E-26 |
| 50 | 0 | -3.75705E-08 | 2.386569E-12 | -1.53706E-16 | 1.786545E-21 | -1.972665E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "imaging scale of 4:1" |
| bf | paraxial image distance from the last surface |  | 12.000001 | mm | 0.003 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space at the full numerical aperture, points on the axis and 10, 15 and 21 mm from it
  are sharp to 0.013 waves rms or better at 405 nm after focusing.
- The first two surfaces of the table are planes without any glass between them; they are kept as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.5 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
