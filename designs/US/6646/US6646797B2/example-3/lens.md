# Catadioptric lithography lens for 193.4 nm, 4 times smaller, NA 0.6

- lens: US6646797B2/example-3
- source: US6646797B2
- example: Working Example 3, Table 7, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride (fluorite) and lithium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- object_field_mm: 144
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for the exposure machines that print computer chips, by Nikon, from the patent
"Exposure apparatus and method". The mask is first copied to a picture in between by lenses that are
passed twice and a concave mirror. All lenses are fluoride crystals.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 193.4 nm, the wavelength of the laser, as
  printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 94.836386 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.15.
- Field: image heights up to 18.
- Image: surface 54, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 650.97957 | 27 | CaF2 | patent surface 1 |
| 2 | sphere | -347.82508 | 1 | air | patent surface 2 |
| 3 | sphere | 215.02562 | 25 | CaF2 | patent surface 3 |
| 4 | sphere | 267.11861 | 16.241393 | air | patent surface 4 |
| 5 | sphere | -1191.93512 | 20 | CaF2 | patent surface 5 |
| 6 | sphere | 376.62657 | 16.421979 | air | patent surface 6 |
| 7 | sphere | 2423.98207 | 19.469031 | CaF2 | patent surface 7 |
| 8 | sphere | 481.45386 | 340.747306 | air | patent surface 8 |
| 9 | sphere | 543.50711 | 45 | CaF2 | patent surface 9 |
| 10 | sphere | -4414.45734 | 293.563955 | air | patent surface 10 |
| 11 | sphere | 555.10097 | 20 | CaF2 | patent surface 11 |
| 12 | sphere | 320.88231 | 7 | air | patent surface 12 |
| 13 | sphere | 366.76657 | 47 | LiF | patent surface 13 |
| 14 | sphere | -566.1383 | 6.046749 | air | patent surface 14 |
| 15 | sphere | -414.83076 | 20 | CaF2 | patent surface 15 |
| 16 | sphere | 2344.01933 | 100.862326 | air | patent surface 16 |
| 17 | sphere | -242.79738 | 25 | CaF2 | patent surface 17 |
| 18 | even asphere | -8238.60039 | 25.961796 | air | patent surface 18 |
| 19 | sphere | -397.44578 | -25.961796 | mirror | concave mirror M1, patent surface 19 |
| 20 | even asphere | -8238.60039 | -25 | CaF2 | patent surface 20 |
| 21 | sphere | -242.79738 | -100.862326 | air | patent surface 21 |
| 22 | sphere | 2344.01933 | -20 | CaF2 | patent surface 22 |
| 23 | sphere | -414.83076 | -6.046749 | air | patent surface 23 |
| 24 | sphere | -566.1383 | -47 | LiF | patent surface 24 |
| 25 | sphere | 366.76657 | -7 | air | patent surface 25 |
| 26 | sphere | 320.88231 | -20 | CaF2 | patent surface 26 |
| 27 | sphere | 555.10097 | -293.563955 | air | patent surface 27 |
| 28 | sphere | -4414.45734 | -45 | CaF2 | patent surface 28 |
| 29 | sphere | 543.50711 | -288.623356 | air | patent surface 29 |
| 30 | sphere | infinity | 210.68423 | mirror | flat mirror M2, drawn straight, patent surface 30 |
| 31 | sphere | 764.66537 | 24 | CaF2 | patent surface 31 |
| 32 | sphere | -1086.13236 | 344.326892 | air | patent surface 32 |
| 33 | sphere | 752.5734 | 28 | CaF2 | patent surface 33 |
| 34 | sphere | -847.8525 | 12.261977 | air | patent surface 34 |
| 35 | sphere | -411.95512 | 22 | CaF2 | patent surface 35 |
| 36 | sphere | -911.01214 | 292.015674 | air | patent surface 36 |
| 37 | sphere | 536.03324 | 30 | CaF2 | patent surface 37 |
| 38 | sphere | 2371.38066 | 193.69893 | air | patent surface 38 |
| 39 | sphere | infinity | 70 | air | aperture stop, patent surface 39 |
| 40 | even asphere | 257.70928 | 40.426938 | CaF2 | patent surface 40 |
| 41 | sphere | 695.08658 | 0.2 | air | patent surface 41 |
| 42 | sphere | 260.6372 | 48 | CaF2 | patent surface 42 |
| 43 | even asphere | -2292.01101 | 16.503311 | air | patent surface 43 |
| 44 | sphere | -1115.57682 | 25 | LiF | patent surface 44 |
| 45 | sphere | 3092.66092 | 15.075726 | air | patent surface 45 |
| 46 | sphere | 234.20418 | 52.919955 | CaF2 | patent surface 46 |
| 47 | sphere | 1020.54167 | 19.298313 | air | patent surface 47 |
| 48 | sphere | 161.80016 | 47.293104 | CaF2 | patent surface 48 |
| 49 | sphere | 98.9793 | 7.175193 | air | patent surface 49 |
| 50 | sphere | 125.35073 | 65.602116 | CaF2 | patent surface 50 |
| 51 | sphere | -965.45665 | 1 | air | patent surface 51 |
| 52 | sphere | infinity | 6 | CaF2 | patent surface 52 |
| 53 | sphere | infinity | 16 | air | patent surface 53 |
| 54 | sphere | infinity |  |  | image |

Index at 193.4 nm, as printed: CaF2 1.501265, LiF 1.441817. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -2.68228E-09 | 9.58987E-15 | -5.86009E-20 | -1.17463E-24 |
| 20 | 0 | -2.68228E-09 | 9.58987E-15 | -5.86009E-20 | -1.17463E-24 |
| 40 | -0.806915 | -1.82595E-09 | -3.30691E-14 | -6.82492E-19 | -1.50418E-23 |
| 43 | 0 | 4.80787E-09 | -9.34126E-14 | 7.11029E-19 | 1.85034E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 16 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis meets within less than 0.1 waves at the best focus.
- The light passes surfaces 9 to 18 twice, before and after the concave mirror. The second pass is
  written out as surfaces 20 to 29.
- The flat mirror M2 (surface 30) is drawn straight.
- The mask is copied to a picture between surfaces 29 and 30 and then made smaller by the second
  group of lenses.
- Field: a ring or slit at image heights of 14 to 18 mm, the heights of the printed curves.
- The table was read by an AI from the text of the patent and traced before it was taken.
