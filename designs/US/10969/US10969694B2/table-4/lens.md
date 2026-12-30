# Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, second example

- lens: US10969694B2/table-4
- source: US10969694B2
- example: Tables 4 and 4A, design M559, in text.md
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
- Stop: surface 33.
- Aperture: numerical aperture 0.5. It is printed for the side of the image.
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.469595 |  |
| 2 | infinity | 14.309414 | air |  |
| 3 | 1601.454014 | 26.901585 | 1.569035 |  |
| 4 | -294.456255 | 0.999673 | air |  |
| 5 | -365.921528 | 10 | 1.469595 |  |
| 6 | 155.952102 | 128.672266 | air | asphere |
| 7 | 1006.522321 | 54.587811 | 1.469595 |  |
| 8 | -227.632906 | 1.489165 | air |  |
| 9 | 342.641138 | 34.468472 | 1.569035 |  |
| 10 | -2229.966423 | 0.999519 | air |  |
| 11 | 132.690286 | 51.967707 | 1.469595 |  |
| 12 | 2320.259303 | 17.147876 | air | asphere |
| 13 | 3041.492254 | 10 | 1.469595 | asphere |
| 14 | 77.021788 | 49.779199 | air |  |
| 15 | -233.338737 | 10 | 1.469595 |  |
| 16 | 149.949556 | 15.488125 | air | asphere |
| 17 | -685.688179 | 19.775505 | 1.469595 |  |
| 18 | -133.540354 | 13.726182 | air |  |
| 19 | -79.419439 | 10 | 1.469595 |  |
| 20 | 165.215872 | 60.547438 | air | asphere |
| 21 | -170.325752 | 22.955284 | 1.441484 |  |
| 22 | -124.247984 | 11.269991 | air |  |
| 23 | -2190.071919 | 45.538744 | 1.441484 |  |
| 24 | -154.031663 | 0.999098 | air |  |
| 25 | 545.808992 | 43.725244 | 1.441484 |  |
| 26 | -229.40637 | 0.999024 | air |  |
| 27 | -251.658109 | 9.999296 | 1.469595 | asphere |
| 28 | 183.764519 | 6.350105 | air |  |
| 29 | 201.746931 | 63.384469 | 1.441484 |  |
| 30 | -193.321898 | 1.96063 | air |  |
| 31 | -193.568772 | 10 | 1.569035 |  |
| 32 | -689.652145 | 20.287795 | air |  |
| 33 | infinity | -19.288279 | air | aperture stop |
| 34 | 493.214873 | 40.580058 | 1.441484 |  |
| 35 | -242.367111 | 0.998401 | air |  |
| 36 | -364.711933 | 10 | 1.530196 |  |
| 37 | 194.064049 | 3.392716 | air |  |
| 38 | 195.755445 | 61.886219 | 1.441484 |  |
| 39 | -202.134241 | 0.998153 | air |  |
| 40 | -258.368083 | 10 | 1.530196 |  |
| 41 | 377.361849 | 0.998542 | air |  |
| 42 | 169.391266 | 49.865594 | 1.441484 |  |
| 43 | -819.400373 | 17.47564 | air |  |
| 44 | -261.304523 | 10 | 1.469595 |  |
| 45 | 306.761975 | 0.998636 | air | asphere |
| 46 | 201.764198 | 39.01184 | 1.441484 |  |
| 47 | -2408.075279 | 0.999741 | air |  |
| 48 | 211.234247 | 41.343974 | 1.441484 |  |
| 49 | -667.553865 | 18.350777 | air |  |
| 50 | 200.734892 | 26.177613 | 1.569035 |  |
| 51 | 4959.675153 | 6.684911 | air |  |
| 52 | -184342.133874 | 10 | 1.469595 | asphere |
| 53 | 78.198234 | 1.9946 | air |  |
| 54 | 77.052486 | 33.979903 | 1.569035 |  |
| 55 | 354.190244 | 8.58586 | air |  |
| 56 | -3344.700847 | 56.363175 | 1.469595 |  |
| 57 | 82675.596313 | 2.005252 | air |  |
| 58 | infinity | 5 | 1.469595 |  |
| 59 | infinity | 12.000001 | air |  |

Materials with their indices at 405, 365 and 436 nm: SILUV 1.469595 / 1.47455 / 1.466705; LLF1
1.569035 / 1.57932 / 1.563301; CAFUV 1.441484 / 1.444913 / 1.439477; N-BK7 1.530196 / 1.53627 /
1.526668.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -7.786744E-08 | 1.848792E-13 | -3.67299E-17 | 4.518481E-22 | -5.082441E-26 |
| 12 | 0 | 2.126713E-08 | -1.667932E-13 | 5.50332E-17 | -2.256047E-21 | 1.553138E-25 |
| 13 | 0 | -3.208221E-10 | 4.003467E-12 | -1.493552E-16 | 1.132035E-20 | 3.321119E-25 |
| 16 | 0 | -1.528982E-07 | 9.061448E-12 | -4.642336E-16 | -1.183157E-19 | 5.546325E-23 |
| 20 | 0 | 4.209405E-08 | -1.932385E-11 | 3.430663E-16 | 1.243714E-19 | -8.442418E-24 |
| 27 | 0 | 3.188153E-09 | -6.86369E-14 | -7.754061E-18 | -3.717181E-22 | -9.780808E-27 |
| 45 | 0 | 3.306062E-08 | 3.378666E-13 | -8.714749E-18 | -1.107411E-21 | 8.329776E-27 |
| 52 | 0 | -7.214481E-08 | 1.127048E-13 | 3.609713E-17 | -8.357575E-21 | 2.966092E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "imaging scale of 4:1" |
| bf | paraxial image distance from the last surface |  | 12.000001 | mm | 0.003 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space at the full numerical aperture, points on the axis and 10, 15 and 21 mm from it
  are sharp to 0.011 waves rms or better at 405 nm after focusing.
- The first two surfaces of the table are planes without any glass between them; they are kept as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.5 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
