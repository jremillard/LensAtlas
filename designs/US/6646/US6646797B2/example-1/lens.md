# Catadioptric lithography lens for 193.4 nm, 4 times smaller, NA 0.6

- lens: US6646797B2/example-1
- source: US6646797B2
- example: Working Example 1, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride (fluorite) and barium fluoride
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

- Object at a distance of 84.572625 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.15.
- Field: image heights up to 18.
- Image: surface 54, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 871.16824 | 27 | CaF2 | patent surface 1 |
| 2 | sphere | -380.20201 | 1 | air | patent surface 2 |
| 3 | sphere | 224.26749 | 25 | CaF2 | patent surface 3 |
| 4 | sphere | 258.64591 | 15.740207 | air | patent surface 4 |
| 5 | sphere | 1940.07786 | 20 | CaF2 | patent surface 5 |
| 6 | sphere | 387.03193 | 17.466259 | air | patent surface 6 |
| 7 | sphere | -36301.92312 | 22.948015 | CaF2 | patent surface 7 |
| 8 | sphere | 517.35208 | 349.972078 | air | patent surface 8 |
| 9 | sphere | 352.71528 | 45 | CaF2 | patent surface 9 |
| 10 | sphere | 13713.82681 | 271.046061 | air | patent surface 10 |
| 11 | sphere | 410.96935 | 40 | CaF2 | patent surface 11 |
| 12 | sphere | -1038.81277 | 10.252945 | air | patent surface 12 |
| 13 | sphere | -428.47645 | 20 | BaF2 | patent surface 13 |
| 14 | sphere | 206.04444 | 1 | air | patent surface 14 |
| 15 | sphere | 210.5064 | 40 | CaF2 | patent surface 15 |
| 16 | sphere | 2181.36614 | 35.003163 | air | patent surface 16 |
| 17 | sphere | -223.34109 | 25 | CaF2 | patent surface 17 |
| 18 | even asphere | -12905.5732 | 20.67482 | air | patent surface 18 |
| 19 | sphere | -375.59609 | -20.67482 | mirror | concave mirror M1, patent surface 19 |
| 20 | even asphere | -12905.5732 | -25 | CaF2 | patent surface 20 |
| 21 | sphere | -223.34109 | -35.003163 | air | patent surface 21 |
| 22 | sphere | 2181.36614 | -40 | CaF2 | patent surface 22 |
| 23 | sphere | 210.5064 | -1 | air | patent surface 23 |
| 24 | sphere | 206.04444 | -20 | BaF2 | patent surface 24 |
| 25 | sphere | -428.47645 | -10.252945 | air | patent surface 25 |
| 26 | sphere | -1038.81277 | -40 | CaF2 | patent surface 26 |
| 27 | sphere | 410.96935 | -271.046061 | air | patent surface 27 |
| 28 | sphere | 13713.82681 | -45 | CaF2 | patent surface 28 |
| 29 | sphere | 352.71528 | -288.378273 | air | patent surface 29 |
| 30 | sphere | infinity | 219.962086 | mirror | flat mirror M2, drawn straight, patent surface 30 |
| 31 | sphere | 676.3505 | 24 | CaF2 | patent surface 31 |
| 32 | sphere | -874.40286 | 369.722215 | air | patent surface 32 |
| 33 | sphere | 1254.34163 | 28 | CaF2 | patent surface 33 |
| 34 | sphere | -976.8066 | 14.522645 | air | patent surface 34 |
| 35 | sphere | -412.5945 | 22 | CaF2 | patent surface 35 |
| 36 | sphere | -621.46447 | 311.589802 | air | patent surface 36 |
| 37 | sphere | 586.39212 | 30 | CaF2 | patent surface 37 |
| 38 | sphere | 3646.08543 | 77.860846 | air | patent surface 38 |
| 39 | sphere | infinity | 76.973258 | air | aperture stop, patent surface 39 |
| 40 | even asphere | 258.44076 | 40.426938 | CaF2 | patent surface 40 |
| 41 | sphere | 1223.19093 | 0.2 | air | patent surface 41 |
| 42 | sphere | 302.72739 | 45 | CaF2 | patent surface 42 |
| 43 | even asphere | 5772.33218 | 15.976633 | air | patent surface 43 |
| 44 | sphere | -1486.32264 | 25 | CaF2 | patent surface 44 |
| 45 | sphere | -3965.41128 | 15.769952 | air | patent surface 45 |
| 46 | sphere | 252.90031 | 55.697827 | CaF2 | patent surface 46 |
| 47 | sphere | 951.03836 | 19.992659 | air | patent surface 47 |
| 48 | sphere | 152.4959 | 47.403052 | CaF2 | patent surface 48 |
| 49 | sphere | 88.34801 | 8.850248 | air | patent surface 49 |
| 50 | sphere | 106.89426 | 66.198893 | CaF2 | patent surface 50 |
| 51 | sphere | -1279.55924 | 1 | air | patent surface 51 |
| 52 | sphere | infinity | 6 | CaF2 | patent surface 52 |
| 53 | sphere | infinity | 16 | air | patent surface 53 |
| 54 | sphere | infinity |  |  | image |

Index at 193.4 nm, as printed: CaF2 1.501265, BaF2 1.569285. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -2.92039E-09 | -4.12188E-14 | 1.25546E-18 | -5.5888E-23 |
| 20 | 0 | -2.92039E-09 | -4.12188E-14 | 1.25546E-18 | -5.5888E-23 |
| 40 | -0.792468 | -1.63748E-09 | -3.74334E-14 | -2.6143E-19 | -5.75093E-23 |
| 43 | 0 | 5.39237E-09 | -7.31731E-14 | -1.82744E-18 | 1.32937E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 16 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 35 is printed as 412.59450. The minus sign is lost: with it the image distance, the
  magnification 1/4 and the sharpness on the axis are all right, and without it the lens does not
  work. In example 3 the same lens has the radius -411.95512.
- The light on the axis meets within less than 0.1 waves at the best focus.
- The light passes surfaces 9 to 18 twice, before and after the concave mirror. The second pass is
  written out as surfaces 20 to 29.
- The flat mirror M2 (surface 30) is drawn straight.
- The mask is copied to a picture between surfaces 29 and 30 and then made smaller by the second
  group of lenses.
- Field: a ring or slit at image heights of 14 to 18 mm, the heights of the printed curves.
- The table was read by an AI from the text of the patent and traced before it was taken.
