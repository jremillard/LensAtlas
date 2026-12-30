# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, sixth example

- lens: US8199400B2/table-11
- source: US8199400B2
- example: Tables 11 and 11A, Fig. 11, in text.md
- type: lithography, mirrors and lenses
- elements: 24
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

- Object at a distance of 35 from surface 1.
- Stop: surface 37.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: object heights up to 66.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 213.125261 | 21.214076 | 1.560786 |  |
| 2 | even asphere | 480.525665 | 1 | air |  |
| 3 | sphere | 185.297502 | 31.99361 | 1.560786 |  |
| 4 | sphere | 7598.261113 | 4.99931 | air |  |
| 5 | sphere | 117.345388 | 11.527031 | 1.560786 |  |
| 6 | sphere | 90.286435 | 62.598487 | air |  |
| 7 | sphere | 309.86109 | 34.537793 | 1.560786 |  |
| 8 | sphere | -255.169966 | 1.000267 | air |  |
| 9 | sphere | 183.493169 | 25.255034 | 1.560786 |  |
| 10 | even asphere | -733.608935 | 19.93261 | air |  |
| 11 | even asphere | 331.584148 | 52.054611 | 1.560786 |  |
| 12 | sphere | -141.351439 | 8.662425 | air |  |
| 13 | sphere | -135.694467 | 12 | 1.560786 |  |
| 14 | sphere | -438.411699 | 16.902875 | air |  |
| 15 | sphere | -80.203122 | 31.804553 | 1.560786 |  |
| 16 | sphere | -123.130978 | 34.20875 | air |  |
| 17 | sphere | -308.56194 | 19.408823 | 1.560786 |  |
| 18 | sphere | -190.486221 | 1.000288 | air |  |
| 19 | sphere | -339.277899 | 24.240054 | 1.560786 |  |
| 20 | sphere | -169.353619 | 266.539075 | air |  |
| 21 | even asphere | -190.594737 | -226.539075 | mirror |  |
| 22 | even asphere | 178.620508 | 266.539075 | mirror |  |
| 23 | sphere | 221.347957 | 30.251017 | 1.560786 |  |
| 24 | sphere | 1463.195317 | 1 | air |  |
| 25 | sphere | 250.202612 | 40.863033 | 1.560786 |  |
| 26 | even asphere | 143.175358 | 28.10582 | air |  |
| 27 | sphere | -407.324144 | 12.000273 | 1.560786 |  |
| 28 | sphere | 115.532167 | 36.89744 | air |  |
| 29 | sphere | -221.836172 | 11.999999 | 1.560786 |  |
| 30 | even asphere | -226.960357 | 1 | air |  |
| 31 | even asphere | 2492.69791 | 55.157108 | 1.560786 |  |
| 32 | sphere | -161.739806 | 1 | air |  |
| 33 | sphere | -695.448789 | 45.255799 | 1.560786 |  |
| 34 | sphere | -259.466566 | 1 | air |  |
| 35 | sphere | 1602.78268 | 56.9581 | 1.560786 |  |
| 36 | sphere | -470.968577 | 1 | air |  |
| 37 | sphere | infinity | 0 | air | plane of the aperture stop |
| 38 | even asphere | 386.901024 | 44.983112 | 1.560786 |  |
| 39 | sphere | -272.274704 | 1 | air |  |
| 40 | sphere | 175.872135 | 43.089438 | 1.560786 |  |
| 41 | even asphere | -2548.763499 | 1 | air |  |
| 42 | sphere | 91.643707 | 37.595346 | 1.560786 |  |
| 43 | sphere | 255.781458 | 1 | air |  |
| 44 | sphere | 67.785174 | 39.963844 | 1.560786 |  |
| 45 | sphere | infinity | 3 | 1.436677 | water |
| 46 | sphere | infinity |  |  | image |

Materials with their indices: SIO2 (fused silica) 1.560786; H20 (water) 1.436677.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.643437E-09 | 1.208889E-14 | 8.824285E-18 | 2.922597E-21 | -2.369521E-25 | 3.356358E-30 | 2.828477E-35 | 1.43086E-38 |
| 10 | 0 | 8.928205E-09 | 1.236176E-11 | -1.197673E-15 | 6.507491E-19 | -1.334779E-22 | 2.670393E-26 | -3.381376E-30 | 2.797022E-34 |
| 11 | 0 | -8.734171E-08 | 2.818326E-12 | -1.228572E-15 | 1.04226E-18 | -3.756091E-23 | -1.47357E-25 | 7.050051E-29 | -9.591943E-33 |
| 21 | -0.496553 | 0 | 5.747313E-15 | -1.412426E-19 | 2.261574E-23 | -1.450149E-27 | 5.77235E-32 | -1.232729E-36 | 1.12021E-41 |
| 22 | -0.336642 | 0 | -6.240079E-15 | 6.784381E-20 | -7.158782E-23 | 8.093083E-27 | -5.720179E-31 | 2.078917E-35 | -3.14552E-40 |
| 26 | 0 | -7.826978E-08 | 1.072045E-12 | 4.523977E-16 | -1.271459E-19 | 3.954232E-23 | -1.083373E-26 | 1.465752E-30 | -8.52065E-35 |
| 30 | 0 | 1.171952E-07 | 5.982055E-12 | -1.760506E-16 | -1.993128E-20 | -9.529811E-24 | 1.085578E-28 | 2.273221E-31 | -2.669719E-35 |
| 31 | 0 | -8.372229E-08 | 1.174253E-12 | -2.681026E-16 | -1.550679E-20 | -1.593859E-24 | -3.657276E-30 | 2.631779E-32 | -7.142431E-36 |
| 38 | 0 | -4.940289E-08 | 4.933796E-13 | 6.928288E-17 | -1.609487E-21 | -7.739698E-26 | 2.774226E-30 | -1.572253E-36 | -4.163468E-40 |
| 41 | 0 | -1.537092E-08 | 3.778447E-12 | -2.017127E-16 | 1.881073E-20 | -2.087789E-24 | 1.840295E-28 | -9.812256E-33 | 2.332003E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space, points of the off-axis field are sharp to about 0.1 to 0.2 waves rms after
  focusing; the indices are printed with six decimals only.
- The field is a rectangle beside the axis, up to 66 mm from it on the mask. On the axis the mirrors
  stand in the way; the axis is used only to check the table.
- The patents US8208198B2, US8208199B2, US8416490B2, US8355201B2 and US8908269B2 print the same
  tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
