# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, third example

- lens: US8199400B2/table-7
- source: US8199400B2
- example: Tables 7 and 7A, Fig. 7, in text.md
- type: lithography, mirrors and lenses
- elements: 44
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.2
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

- Object at a distance of 35.099987 from surface 1, in a medium 1.00030168.
- Stop: surface 37.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: object heights up to 66.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 127.537708 | 53.812686 | 1.5607857 |  |
| 2 | sphere | -1424.403792 | 3.183483 | air |  |
| 3 | sphere | -759.069196 | 12 | 1.5607857 |  |
| 4 | even asphere | 433.221851 | 0.999992 | 1.00029966 |  |
| 5 | sphere | 138.239142 | 29.708609 | 1.5607857 |  |
| 6 | sphere | 417.683183 | 28.068546 | 1.00029966 |  |
| 7 | sphere | 178.55362 | 36.417688 | 1.5607857 |  |
| 8 | sphere | -494.07005 | 2.060781 | 1.00029966 |  |
| 9 | sphere | 155.188372 | 24.032084 | 1.5607857 |  |
| 10 | even asphere | 599.310224 | 35.766015 | 1.00029966 |  |
| 11 | sphere | -222.232519 | 15.518078 | 1.5607857 |  |
| 12 | sphere | -158.540648 | 83.688942 | 1.00029966 |  |
| 13 | sphere | -340.58772 | 31.059836 | 1.5607857 |  |
| 14 | sphere | -151.34275 | 0.999997 | 1.00029966 |  |
| 15 | sphere | -3390.668582 | 33.959537 | 1.5607857 |  |
| 16 | sphere | -231.522766 | 249.6227 | 1.00029966 |  |
| 17 | even asphere | -184.547095 | -209.6227 | mirror |  |
| 18 | even asphere | 167.029818 | 249.92793 | mirror |  |
| 19 | sphere | 621.261771 | 25.224239 | 1.5607857 |  |
| 20 | sphere | -556.892379 | 11.423072 | 1.00029966 |  |
| 21 | sphere | 928.352541 | 31.861443 | 1.5607857 |  |
| 22 | even asphere | -3894.042096 | 4.258076 | 1.00029966 |  |
| 23 | sphere | -515.240387 | 10.001518 | 1.5607857 |  |
| 24 | sphere | 128.35306 | 19.188164 | 1.00029966 |  |
| 25 | sphere | 308.870114 | 10.000043 | 1.5607857 |  |
| 26 | sphere | 137.165863 | 21.160324 | 1.00029966 |  |
| 27 | sphere | 535.690303 | 10.000083 | 1.5607857 |  |
| 28 | sphere | 270.832047 | 16.021774 | 1.00029966 |  |
| 29 | sphere | 6886.310806 | 36.167214 | 1.5607857 |  |
| 30 | even asphere | -205.759199 | 3.943304 | 1.00029966 |  |
| 31 | even asphere | -673.879021 | 20.931667 | 1.5607857 |  |
| 32 | sphere | -289.392079 | 17.53001 | 1.00029966 |  |
| 33 | sphere | -578.552137 | 45.351534 | 1.5607857 |  |
| 34 | sphere | -180.862466 | 0.999999 | 1.00029966 |  |
| 35 | sphere | 486.683329 | 67.153511 | 1.5607857 |  |
| 36 | sphere | -560.582675 | -0.510173 | 1.00029966 |  |
| 37 | sphere | infinity | 8.553303 | 1.00029966 | plane of the aperture stop |
| 38 | even asphere | 804.757635 | 41.461871 | 1.5607857 |  |
| 39 | sphere | -290.647705 | 1.000095 | 1.00029966 |  |
| 40 | sphere | 251.571322 | 46.634322 | 1.5607857 |  |
| 41 | even asphere | -989.86448 | 1.000042 | 1.00029966 |  |
| 42 | sphere | 86.546078 | 40.283002 | 1.5607857 |  |
| 43 | sphere | 219.985874 | 0.999974 | 1.00029966 |  |
| 44 | sphere | 87.427095 | 40.057397 | 1.5607857 |  |
| 45 | sphere | infinity | 3 | 1.43667693 | water |
| 46 | sphere | infinity |  |  | image |

Materials with their indices: LUFTV193 (air) 1.00030168; SIO2V (fused silica) 1.5607857; N2VP950
(nitrogen) 1.00029966; H2OV193 (water) 1.43667693.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 6.03E-08 | 7.6E-12 | -2.87E-17 | -1.68E-21 | 1.4E-24 | 2.15E-30 | -1.03E-32 | 1.22E-36 |
| 10 | 0 | 4.24E-07 | -3.19E-11 | 1.88E-14 | -2.25E-18 | 1.47E-21 | 4.27E-25 | -5.55E-28 | 1.42E-31 |
| 17 | -0.746204 | 0 | 3.46E-14 | -2.87E-19 | 1.04E-22 | -7.95E-27 | 3.94E-31 | -1.07E-35 | 1.22E-40 |
| 18 | -0.286924 | 0 | 6.73E-15 | -1.19E-18 | 2.14E-22 | -2.28E-26 | 1.46E-30 | -5.11E-35 | 7.66E-40 |
| 22 | 0 | -1.62E-07 | 5.78E-12 | 2.8E-16 | 2.7E-22 | -1.87E-24 | 1.45E-28 | -5.39E-33 | 1.42E-36 |
| 30 | 0 | 5.31E-08 | 1.81E-12 | 1.2E-16 | -4.21E-21 | -3.09E-25 | -6.36E-31 | -1.97E-33 | -7.59E-38 |
| 31 | 0 | -5.32E-08 | -1.14E-13 | 8.83E-17 | -8.32E-21 | 3.44E-25 | -3.35E-29 | 1.94E-33 | -2.07E-37 |
| 38 | 0 | -3.9E-08 | 4.45E-15 | 4.67E-17 | -1.21E-21 | 3.05E-27 | 9.87E-32 | 3.24E-38 | 7.29E-42 |
| 41 | 0 | -2.16E-08 | 2.47E-12 | -8.51E-17 | 3.85E-21 | -1.62E-25 | 5.85E-30 | -6.78E-35 | -7.43E-40 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the aspheric terms with three digits only. As printed, the light of the off-axis
  field comes together within a few waves; changes of the terms inside this rounding bring it to
  about 0.004 waves rms for points 68 to 98 % of the way out in the field, as good as the 4 to 6
  thousandths of a wave the text gives. So the table is right, but a computer model needs the terms
  optimized again.
- The field is a rectangle beside the axis, up to 66 mm from it on the mask. On the axis the mirrors
  stand in the way; the axis is used only to check the table.
- The patents US8208198B2, US8208199B2, US8416490B2, US8355201B2 and US8908269B2 print the same
  tables.
- The space before the first surface is air of index 1.00030168 by the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
