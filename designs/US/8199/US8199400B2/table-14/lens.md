# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.3, ninth example

- lens: US8199400B2/table-14
- source: US8199400B2
- example: Tables 14 and 14A, Fig. 14, in text.md
- type: lithography, mirrors and lenses
- elements: 24
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.3
- wavelength_um: 0.1933
- reading: AI

## Description

A projection system by Carl Zeiss SMT for printing the finest structures of computer chips with
light of 193 nm and water between lens and wafer, from the patent "Catadioptric projection
objective". All lenses and the two concave mirrors stand on one straight axis; the light forms two
pictures on its way, both between the mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 35 from surface 1.
- Stop: surface 39.
- Aperture: numerical aperture 1.3. It is printed for the side of the image.
- Field: object heights up to 65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 264.155216 | 53.039363 | 1.5607857 |  |
| 2 | even asphere | -708.29109 | 15.80469 | air |  |
| 3 | sphere | 198.655375 | 49.267177 | 1.5607857 |  |
| 4 | sphere | -296.847851 | 1.032629 | air |  |
| 5 | sphere | 188395.3333 | 12.000019 | 1.5607857 |  |
| 6 | sphere | 102.545536 | 14.972935 | air |  |
| 7 | sphere | 142.785896 | 38.44762 | 1.5607857 |  |
| 8 | sphere | 7336.068136 | 1 | air |  |
| 9 | sphere | 106.928203 | 12.000081 | 1.5607857 |  |
| 10 | sphere | 85.093164 | 1.641753 | air |  |
| 11 | sphere | 76.898689 | 64.469228 | 1.5607857 |  |
| 12 | even asphere | -453690.3967 | 0.494708 | air |  |
| 13 | even asphere | 151.681366 | 18.484685 | 1.5607857 |  |
| 14 | sphere | -363.490767 | 1.138548 | air |  |
| 15 | sphere | -423.037048 | 10 | 1.5607857 |  |
| 16 | sphere | 513.67606 | 37.991004 | air |  |
| 17 | sphere | -54.826872 | 16.135714 | 1.5607857 |  |
| 18 | sphere | -76.475326 | 2.91112 | air |  |
| 19 | even asphere | -235.467293 | 87.250476 | 1.5607857 |  |
| 20 | sphere | -123.833603 | 270.153968 | air |  |
| 21 | even asphere | -189.904942 | -230.153968 | mirror |  |
| 22 | even asphere | 175.052549 | 279.034717 | mirror |  |
| 23 | sphere | 584.131276 | 18.62041 | 1.5607857 |  |
| 24 | even asphere | 111.389792 | 27.300612 | air |  |
| 25 | even asphere | -1516.326452 | 12.000002 | 1.5607857 |  |
| 26 | sphere | 147.378607 | 31.451574 | air |  |
| 27 | sphere | -362.020208 | 12 | 1.5607857 |  |
| 28 | even asphere | -208.499815 | 1.640751 | air |  |
| 29 | even asphere | 2551.550571 | 58.800655 | 1.5607857 |  |
| 30 | sphere | -162.566587 | 1 | air |  |
| 31 | sphere | -596.110808 | 30.823878 | 1.5607857 |  |
| 32 | sphere | -242.915533 | 1.000004 | air |  |
| 33 | sphere | -1403.743088 | 66.546477 | 1.5607857 |  |
| 34 | sphere | -315.509469 | 1.000866 | air |  |
| 35 | even asphere | 408.007384 | 50.326509 | 1.5607857 |  |
| 36 | sphere | -350.602433 | 1 | air |  |
| 37 | sphere | -1141.174919 | 18.698745 | 1.5607857 |  |
| 38 | even asphere | -446.728577 | -3.536343 | air |  |
| 39 | sphere | infinity | 4.536343 | air | plane of the aperture stop |
| 40 | sphere | 159.383791 | 42.840202 | 1.5607857 |  |
| 41 | even asphere | 3177.374501 | 1 | air |  |
| 42 | sphere | 78.804469 | 35.408881 | 1.5607857 |  |
| 43 | sphere | 170.008236 | 1 | air |  |
| 44 | sphere | 55.898462 | 33.213214 | 1.5607857 |  |
| 45 | sphere | infinity | 3 | 1.43667693 | water |
| 46 | sphere | infinity |  |  | image |

Materials with their indices: SIO2V (fused silica) 1.5607857; H2OV193 (water) 1.43667693.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.78E-08 | 2.66E-12 | -1.97E-16 | 2.37E-20 | -2.23E-24 | 1.48E-28 | -9.02E-34 | -2.19E-37 |
| 12 | 0 | 3.57E-07 | 1.96E-11 | 6.31E-15 | -9.55E-19 | -2.55E-22 | -8.65E-26 | 2.04E-29 | -1.29E-32 |
| 13 | 0 | -5.44E-08 | -2.4E-11 | 8.87E-15 | -7.06E-18 | 1.67E-21 | -2.22E-25 | -1.24E-28 | 8.07E-33 |
| 19 | 0 | 3.83E-08 | 2.56E-13 | -2.12E-16 | 5.73E-21 | -1E-24 | 2.39E-28 | 1.26E-32 | -1.88E-36 |
| 21 | -0.447479 | 0 | -5.59E-16 | 3.43E-19 | -3.56E-23 | 2.72E-27 | -1.16E-31 | 2.72E-36 | -2.6E-41 |
| 22 | -0.269196 | 0 | -2.35E-15 | 4.59E-21 | -1.95E-23 | 2.32E-27 | -1.42E-31 | 4.52E-36 | -5.19E-41 |
| 24 | 0 | -1.9E-07 | -9.95E-12 | -5.46E-16 | 1.36E-20 | 1.11E-23 | -1.76E-27 | 1.2E-30 | -6.74E-35 |
| 25 | 0 | -1.07E-07 | 1.9E-12 | -1.31E-16 | -8.66E-20 | 6.8E-23 | -1.45E-26 | 3.34E-30 | -2.43E-34 |
| 28 | 0 | 7.94E-08 | 3.38E-12 | 5.77E-17 | -3.25E-20 | -2.17E-25 | 4.68E-30 | 4.57E-32 | 1.76E-36 |
| 29 | 0 | -4.11E-08 | -9.39E-13 | -3.94E-17 | 7.4E-21 | -7.5E-24 | 1.58E-27 | -1.55E-31 | 6.35E-36 |
| 35 | 0 | -5.52E-08 | 2.65E-13 | 8.42E-17 | 3.45E-21 | -2.31E-25 | 2.28E-31 | 2.16E-35 | 2.04E-39 |
| 38 | 0 | -1.11E-08 | 8.65E-13 | 3.74E-17 | 3.35E-21 | -4.18E-25 | 2.67E-29 | -8.47E-34 | 5.77E-39 |
| 41 | 0 | -2.87E-08 | 2.22E-12 | -1.63E-16 | 2.19E-20 | -1.18E-24 | -2.24E-29 | 5.71E-33 | -1.82E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the aspheric terms with three digits only. As printed, the light of the off-axis
  field comes together within a few waves; changes of the terms inside this rounding bring it to
  about 0.008 waves rms for points 68 to 98 % of the way out in the field. So the table is right,
  but a computer model needs the terms optimized again.
- The field is a rectangle beside the axis, up to 65 mm from it on the mask. On the axis the mirrors
  stand in the way; the axis is used only to check the table.
- The patents US8208198B2, US8208199B2, US8416490B2, US8355201B2 and US8908269B2 print the same
  tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.3 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
