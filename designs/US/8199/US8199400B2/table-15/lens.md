# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.3, tenth example

- lens: US8199400B2/table-15
- source: US8199400B2
- example: Tables 15 and 15A, Fig. 15, in text.md
- type: lithography, mirrors and lenses
- elements: 25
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
- Stop: surface 41.
- Aperture: numerical aperture 1.3. It is printed for the side of the image.
- Field: object heights up to 65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 220.440206 | 90.193314 | 1.5607857 |  |
| 2 | even asphere | -2258.387326 | 0.099978 | air |  |
| 3 | sphere | 191.078269 | 45.21979 | 1.5607857 |  |
| 4 | sphere | -346.939277 | 5.038291 | air |  |
| 5 | sphere | -862.704276 | 11.999955 | 1.5607857 |  |
| 6 | sphere | 106.229194 | 9.360323 | air |  |
| 7 | sphere | 124.368852 | 37.350319 | 1.5607857 |  |
| 8 | sphere | 2278.621151 | 1 | air |  |
| 9 | sphere | 130.547812 | 11.999956 | 1.5607857 |  |
| 10 | sphere | 97.147988 | 1.00002 | air |  |
| 11 | sphere | 80.762223 | 48.20009 | 1.5607857 |  |
| 12 | even asphere | -836.844333 | 0.735286 | air |  |
| 13 | even asphere | 146.655061 | 35.349711 | 1.5607857 |  |
| 14 | sphere | -325.682663 | 5.303246 | air |  |
| 15 | sphere | -237.715704 | 10 | 1.5607857 |  |
| 16 | sphere | 97614.51754 | 31.113387 | air |  |
| 17 | sphere | -55.878516 | 25.725119 | 1.5607857 |  |
| 18 | sphere | -84.463856 | 3.412335 | air |  |
| 19 | even asphere | -206.813589 | 73.554079 | 1.5607857 |  |
| 20 | sphere | -122.996844 | 265.817443 | air |  |
| 21 | even asphere | -188.846432 | -225.817443 | mirror |  |
| 22 | even asphere | 170.512895 | 266.104304 | mirror |  |
| 23 | sphere | 617.040338 | 25.358997 | 1.5607857 |  |
| 24 | sphere | -340.978557 | 1 | air |  |
| 25 | even asphere | -575.873317 | 11.999961 | 1.5607857 |  |
| 26 | sphere | 127.056764 | 29.486792 | air |  |
| 27 | even asphere | -919.909026 | 11.999959 | 1.5607857 |  |
| 28 | sphere | 141.247218 | 33.090673 | air |  |
| 29 | sphere | -327.789177 | 14.007072 | 1.5607857 |  |
| 30 | even asphere | -187.527488 | 1.002508 | air |  |
| 31 | even asphere | 1268.298268 | 66.023641 | 1.5607857 |  |
| 32 | sphere | -172.960759 | 1 | air |  |
| 33 | sphere | -551.894279 | 31.122194 | 1.5607857 |  |
| 34 | sphere | -248.493705 | 2.656579 | air |  |
| 35 | sphere | -5734.547222 | 50.472484 | 1.5607857 |  |
| 36 | sphere | -350.590281 | 3.163294 | air |  |
| 37 | even asphere | 402.358109 | 43.558538 | 1.5607857 |  |
| 38 | sphere | -381.952357 | 1 | air |  |
| 39 | sphere | -1074.912987 | 18.425846 | 1.5607857 |  |
| 40 | even asphere | -432.576165 | -8.977508 | air |  |
| 41 | sphere | infinity | 9.977508 | air | plane of the aperture stop |
| 42 | sphere | 180.300844 | 40.797225 | 1.5607857 |  |
| 43 | even asphere | 6426.19364 | 1 | air |  |
| 44 | sphere | 84.482776 | 36.262612 | 1.5607857 |  |
| 45 | sphere | 215.215262 | 1 | air |  |
| 46 | sphere | 53.879713 | 33.812201 | 1.5607857 |  |
| 47 | sphere | infinity | 3 | 1.43667693 | water |
| 48 | sphere | infinity |  |  | image |

Materials with their indices: SIO2V (fused silica) 1.5607857; H2OV193 (water) 1.43667693.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.23E-08 | 4.33E-12 | -3.03E-16 | 2.79E-20 | -3.36E-24 | 2.26E-28 | -2.8E-33 | -1.73E-37 |
| 12 | 0 | 1.88E-07 | 2.77E-11 | -4.05E-15 | -2.39E-18 | 1.4E-21 | -3.87E-25 | 5.49E-29 | -3.09E-33 |
| 13 | 0 | -1.64E-07 | -1.41E-12 | -5.95E-15 | -2.18E-18 | 6.2E-22 | -4.85E-26 | 2.56E-29 | -4.08E-33 |
| 19 | 0 | 1E-08 | -4.07E-13 | -1.03E-16 | 2.01E-20 | -6.52E-24 | 1.34E-27 | -1.27E-31 | 5.46E-36 |
| 21 | -0.468594 | 0 | 1.68E-16 | 2.66E-19 | -2.52E-23 | 1.91E-27 | -8.03E-32 | 1.83E-36 | -1.72E-41 |
| 22 | -0.258782 | 0 | -2.25E-15 | 4.56E-19 | -7.45E-23 | 7.82E-27 | -4.5E-31 | 1.44E-35 | -1.76E-40 |
| 25 | 0 | 1.46E-07 | -1.14E-11 | 1.33E-15 | -1.5E-19 | 7.5E-24 | 1.43E-28 | -1.3E-31 | 1.14E-35 |
| 27 | 0 | -1.45E-07 | 1.44E-11 | 1.58E-16 | -1.6E-19 | 6.2E-23 | -1.02E-26 | 1.65E-30 | -1.59E-34 |
| 30 | 0 | 6.78E-08 | 5.29E-12 | 2.99E-17 | -3.15E-20 | 3.57E-24 | -7.69E-28 | 6.47E-32 | -4.37E-37 |
| 31 | 0 | -4.22E-08 | -1.13E-13 | -2.12E-16 | 3.7E-20 | -8.27E-24 | 1.28E-27 | -1.13E-31 | 4.59E-36 |
| 37 | 0 | -5.99E-08 | 4.92E-13 | 8.41E-17 | 4.25E-21 | -2.88E-25 | 5.24E-31 | 5.37E-35 | 1.09E-39 |
| 40 | 0 | -1.37E-08 | 1.2E-12 | 1.32E-17 | 5.28E-21 | -5.23E-25 | 2.93E-29 | -9.06E-34 | 2.79E-39 |
| 43 | 0 | -2.1E-08 | 1.02E-12 | -2.69E-18 | 7.37E-21 | -3.9E-25 | -7.25E-30 | 1.51E-33 | -1.24E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the aspheric terms with three digits only. As printed, the light of the off-axis
  field comes together within a few waves; changes of the terms inside this rounding bring it to
  about 0.009 waves rms for points 68 to 98 % of the way out in the field. So the table is right,
  but a computer model needs the terms optimized again.
- The field is a rectangle beside the axis, up to 65 mm from it on the mask. On the axis the mirrors
  stand in the way; the axis is used only to check the table.
- The patents US8208198B2, US8208199B2, US8416490B2, US8355201B2 and US8908269B2 print the same
  tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.3 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
