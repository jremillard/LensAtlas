# Catadioptric lithography lens for 366 nm, 4 times smaller, NA 0.7

- lens: US5537260A/table-3
- source: US5537260A
- example: Table 3, FIG. 3, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: seven glasses for 365 nm and a cube of fused silica, index calculated
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- object_field_mm: 106.0
- wavelength_um: 0.3655
- reading: AI

## Description

A reduction lens for step-and-scan machines that print computer chips with the 365 nm light of a
mercury lamp, by SVG Lithography Systems, from the patent "Catadioptric optical reduction system
with high numerical aperture". Lenses, a flat mirror and more lenses send the light through a beam
splitter cube to an aspheric concave mirror. On the way back the cube sends it to the last lenses,
which focus it on the wafer. The lenses are of seven glasses for 365 nm and a cube of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 365.5 nm, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 59.296 from surface 1.
- Stop: surface 25, diameter 188.174.
- Numerical aperture at the object 0.175.
- Field: object heights up to 53.
- Image: surface 43, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -620.7809 | 20.2974 | PBM2Y | patent element 212, front |
| 2 | sphere | 361.8305 | 2.6174 | air | patent element 212, back |
| 3 | sphere | 515.7935 | 39.8858 | PBM2Y | patent element 214, front |
| 4 | sphere | -455.1015 | 14.7197 | air | patent element 214, back |
| 5 | sphere | 431.3189 | 36.9329 | BSL7Y | patent element 216, front |
| 6 | sphere | -239.4002 | 0.5 | air | patent element 216, back |
| 7 | sphere | -259.6013 | 26.3534 | PBM2Y | patent element 218, front |
| 8 | sphere | 685.3286 | 1.4303 | air | patent element 218, back |
| 9 | sphere | 361.5709 | 23.3934 | BAL15Y | patent element 220, front |
| 10 | sphere | -1853.2955 | 131.8538 | air | patent element 220, back |
| 11 | sphere | infinity | -77.8469 | mirror | mirror 222, flat, turns the light by 90 degrees, drawn straight |
| 12 | sphere | -429.295 | -32.3086 | PBL6Y | patent element 224, front |
| 13 | sphere | 455.4247 | -27.6206 | air | patent element 224, back |
| 14 | sphere | 401.0363 | -12 | BSL7Y | patent element 226, front |
| 15 | sphere | -180.0031 | -5.6227 | air | patent element 226, back |
| 16 | sphere | -258.4722 | -26.1321 | PBM8Y | patent element 228, front |
| 17 | sphere | 1301.3764 | -2 | air | patent element 228, back |
| 18 | sphere | -1282.8931 | -12 | BSL7Y | patent element 230, front |
| 19 | sphere | -180.2226 | -19.7282 | air | patent element 230, back |
| 20 | sphere | infinity | -91.7349 | SiO2 | patent element 232, front |
| 21 | sphere | infinity | 91.7349 | mirror | patent element 232, back, mirror 238, flat, diagonal of the beam splitter cube, drawn straight |
| 22 | sphere | infinity | 2 | air | patent element 232, back |
| 23 | sphere | infinity | 6 | SiO2 | patent element 234, front |
| 24 | sphere | infinity | 18.2715 | air | patent element 234, back |
| 25 | even asphere | -342.8790871187 | -18.2715 | mirror | mirror 236, stop |
| 26 | sphere | infinity | -6 | SiO2 | patent element 234, front |
| 27 | sphere | infinity | -2 | air | patent element 234, back |
| 28 | sphere | infinity | -91.7349 | SiO2 | patent element 232, front |
| 29 | sphere | infinity | -70 | SiO2 | patent element 232, back, front of patent element 232 |
| 30 | sphere | infinity | -2 | air | patent element 232, back |
| 31 | sphere | infinity | -4.5 | SiO2 | patent element 240, front |
| 32 | sphere | infinity | -0.5 | air | patent element 240, back |
| 33 | sphere | -119.8912 | -18.6508 | BSM51Y | patent element 242, front |
| 34 | sphere | -610.684 | -0.5 | air | patent element 242, back |
| 35 | sphere | -114.1327 | -21.1139 | BSL7Y | patent element 244, front |
| 36 | sphere | 384.9135 | -13.0576 | PBL26Y | patent element 244, back, front of patent element 246 |
| 37 | sphere | -70.2077 | -2.8552 | air | patent element 246, back |
| 38 | sphere | -85.7858 | -16.9147 | BSM51Y | patent element 248, front |
| 39 | sphere | -400.324 | -0.818 | air | patent element 248, back |
| 40 | sphere | -151.5235 | -19.581 | BSM51Y | patent element 250, front |
| 41 | sphere | -54.0114 | -6.3947 | PBL6Y | patent element 250, back, front of patent element 252 |
| 42 | sphere | -2011.1057 | -4 | air | patent element 252, back |
| 43 | sphere | infinity |  |  | image |

Index at 365.5 nm: SiO2 (fused silica) 1.47447, PBM2Y 1.66611, BSL7Y 1.53565, BAL15Y 1.58001, PBL6Y
1.55946, PBM8Y 1.63583, BSM51Y 1.62732, PBL26Y 1.602. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 25 | 0 | -1.27285E-09 | -1.92865E-14 | 6.21813E-19 | -6.80975E-23 | 6.04233E-27 | 3.64479E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | -4 | mm | 0.002 | printed | the last thickness of the table |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses, made by Ohara for 365 nm (names with a Y), and prints no index. The
  indices at 365.5 nm follow from the dispersion formulas of these glasses in the database
  refractiveindex.info and, for fused silica, from Malitson. With them the light on the axis meets
  within 0.1 waves at NA 0.7 and the image lies at the printed distance, so the whole table is
  right.
- The patent prints D of the asphere (the term of r^10) as -6.80975 x 10^23. The minus sign of the
  exponent is missing. It is 10^-23 here.
- The patent prints the material of the beam splitter cube once as "Space". It is fused silica, as
  in the row before.
- Field: the table prints a diameter of 26.5002 mm for the image, and the patent speaks of a field
  of 26 x 5 mm. Four times half of that diameter is the height on the mask.
- The stop is close to the concave mirror. The table prints it in the row of the mirror, with a
  diameter of 188.174 mm.
- A concave mirror behind a beam splitter cube: the light passes the cube twice and is turned to the
  side the second time. The table is drawn straight, without the angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
