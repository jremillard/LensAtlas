# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.3, seventh example

- lens: US8199400B2/table-12
- source: US8199400B2
- example: Tables 12 and 12A, Fig. 12, in text.md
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
- Field: object heights up to 66.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 251.921115 | 26.62683 | 1.56038308 |  |
| 2 | sphere | -989.210896 | 1 | air |  |
| 3 | sphere | 226.732024 | 32.025623 | 1.56038308 |  |
| 4 | sphere | 1085.208221 | 1 | air |  |
| 5 | sphere | 128.283517 | 22.646566 | 1.56038308 |  |
| 6 | sphere | 88.961725 | 15.545973 | air |  |
| 7 | sphere | 125.835208 | 59.877475 | 1.56038308 |  |
| 8 | sphere | -376.328333 | 1 | air |  |
| 9 | sphere | 291.512418 | 41.049599 | 1.56038308 |  |
| 10 | even asphere | -247.107293 | 6.176611 | air |  |
| 11 | sphere | 152.969724 | 21.192151 | 1.56038308 |  |
| 12 | sphere | 228.518434 | 5.482582 | air |  |
| 13 | sphere | 1248.660787 | 43.964726 | 1.56038308 |  |
| 14 | sphere | -152.706184 | 12.818026 | air |  |
| 15 | sphere | -87.366215 | 15.60332 | 1.56038308 |  |
| 16 | sphere | -85.682846 | 3.636916 | air |  |
| 17 | sphere | -86.526213 | 23.242695 | 1.56038308 |  |
| 18 | sphere | -108.668356 | 1 | air |  |
| 19 | even asphere | -200 | 16.671044 | 1.56038308 |  |
| 20 | sphere | -142.798216 | 250.765038 | air |  |
| 21 | even asphere | -166.718612 | -210.765038 | mirror |  |
| 22 | even asphere | 174.284123 | 264.180115 | mirror |  |
| 23 | sphere | 285.315103 | 27.076989 | 1.56038308 |  |
| 24 | sphere | 1483.882926 | 52.740402 | air |  |
| 25 | sphere | 185.601922 | 11.999964 | 1.56038308 |  |
| 26 | even asphere | 111.087869 | 22.323131 | air |  |
| 27 | sphere | 1952.941696 | 12 | 1.56038308 |  |
| 28 | sphere | 111.206342 | 58.54433 | air |  |
| 29 | sphere | -126.687949 | 9.999452 | 1.56038308 |  |
| 30 | even asphere | -155.19187 | 1 | air |  |
| 31 | even asphere | 1585.242523 | 54.769473 | 1.56038308 |  |
| 32 | sphere | -154.387429 | 1 | air |  |
| 33 | sphere | -348.074244 | 55.068746 | 1.56038308 |  |
| 34 | sphere | -243.634705 | 1 | air |  |
| 35 | sphere | -1336.659415 | 41.515446 | 1.56038308 |  |
| 36 | sphere | -276.658598 | 1 | air |  |
| 37 | even asphere | 435.341885 | 31.595504 | 1.56038308 |  |
| 38 | sphere | -3129.657481 | 1.00012 | air |  |
| 39 | sphere | 2105.975535 | 44.442342 | 1.56038308 |  |
| 40 | even asphere | -300.54242 | -13.727335 | air |  |
| 41 | sphere | infinity | 14.727335 | air | plane of the aperture stop |
| 42 | sphere | 267.42491 | 43.877196 | 1.56038308 |  |
| 43 | even asphere | 7074.847026 | 1 | air |  |
| 44 | sphere | 96.288803 | 41.059596 | 1.56038308 |  |
| 45 | sphere | 228.69124 | 1 | air |  |
| 46 | sphere | 61.190052 | 42.233094 | 1.56038308 |  |
| 47 | sphere | infinity | 3 | 1.437 | water |
| 48 | sphere | infinity |  |  | image |

Materials with their indices: SILUV (fused silica) 1.56038308; WATER (water) 1.437.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 3.04E-07 | 4.29E-11 | -1.17E-14 | 4.44E-18 | -1.37E-21 | 2.64E-25 | -4.76E-29 | 2.93E-33 |
| 19 | 0 | -2.32E-08 | 2.52E-13 | -8.41E-18 | -1.26E-20 | 4.9E-25 | -2.31E-28 | 2.58E-32 | -2.18E-36 |
| 21 | -0.418696 | 0 | 6.76E-15 | 7.47E-20 | -4.44E-24 | 8.79E-28 | -4.77E-32 | 1.37E-36 | -1.19E-41 |
| 22 | -0.381372 | 0 | -3.96E-15 | 1.19E-19 | -6.18E-23 | 5.39E-27 | -3.03E-31 | 9.32E-36 | -1.19E-40 |
| 26 | 0 | -1.87E-07 | -1.36E-11 | -1.96E-16 | -5.5E-21 | 4.78E-24 | -9.08E-28 | 7.93E-32 | -5.07E-36 |
| 30 | 0 | 1.24E-07 | 9.26E-12 | 4.76E-16 | 1.38E-20 | -7.47E-24 | 5.98E-28 | -7.73E-32 | 7.38E-36 |
| 31 | 0 | -6.86E-08 | -4.81E-14 | 7.52E-17 | -1.74E-20 | 8.52E-25 | -2.23E-29 | -3.06E-33 | 1.25E-37 |
| 37 | 0 | -4.46E-08 | -5.47E-13 | 5.21E-17 | 6.91E-22 | -2.4E-26 | -2.11E-31 | -2.39E-35 | 5.01E-40 |
| 40 | 0 | -2.05E-09 | 1.28E-13 | 1.78E-17 | -6.14E-22 | 4.48E-26 | -1.55E-30 | 1.88E-35 | -4.01E-40 |
| 43 | 0 | -8.05E-08 | 5.05E-12 | -2.49E-16 | 1.14E-20 | -3.4E-25 | 2.27E-30 | 2.38E-34 | -5.88E-39 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the aspheric terms with three digits only. As printed, the light of the off-axis
  field comes together within a few waves; changes of the terms inside this rounding bring it to
  about 0.006 waves rms for the points that could be traced, as good as the 4 to 6 thousandths of a
  wave the text gives. So the table is right, but a computer model needs the terms optimized again.
- The field is a rectangle beside the axis, up to 66 mm from it on the mask. On the axis the mirrors
  stand in the way; the axis is used only to check the table.
- The patents US8208198B2, US8208199B2, US8416490B2, US8355201B2 and US8908269B2 print the same
  tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.3 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
