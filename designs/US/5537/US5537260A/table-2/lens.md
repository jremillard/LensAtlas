# Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.7

- lens: US5537260A/table-2
- source: US5537260A
- example: Table 2, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: fused silica and calcium fluoride, index calculated
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- object_field_mm: 106.0
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for step-and-scan machines that print computer chips with an argon fluoride laser,
by SVG Lithography Systems, from the patent "Catadioptric optical reduction system with high
numerical aperture". Lenses, a flat mirror and more lenses send the light through a beam splitter
cube to an aspheric concave mirror. On the way back the cube sends it to the last lenses, which
focus it on the wafer. The lenses are of fused silica and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 193.3 nm, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60.4852 from surface 1.
- Stop: surface 25, diameter 188.568.
- Numerical aperture at the object 0.175.
- Field: object heights up to 53.
- Image: surface 43, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -205.5158 | 15.2158 | SiO2 | patent element 112, front |
| 2 | sphere | 539.1791 | 8.8054 | air | patent element 112, back |
| 3 | sphere | 2080.97 | 32.4984 | SiO2 | patent element 114, front |
| 4 | sphere | -210.6539 | 1.2676 | air | patent element 114, back |
| 5 | sphere | 310.4463 | 40.7304 | CaF2 | patent element 116, front |
| 6 | sphere | 700.3748 | 0.5 | air | patent element 116, back |
| 7 | sphere | 634.182 | 27.5892 | SiO2 | patent element 118, front |
| 8 | sphere | -798.8523 | 0.5 | air | patent element 118, back |
| 9 | sphere | 1480.0597 | 25.4322 | SiO2 | patent element 120, front |
| 10 | sphere | 1312.1247 | 136.2343 | air | patent element 120, back |
| 11 | sphere | infinity | -74 | mirror | mirror 122, flat, turns the light by 90 degrees, drawn straight |
| 12 | sphere | -761.9176 | -19.215 | SiO2 | patent element 124, front |
| 13 | sphere | 1088.9351 | -19.9465 | air | patent element 124, back |
| 14 | sphere | 648.8361 | -12 | CaF2 | patent element 126, front |
| 15 | sphere | -202.5872 | -7.6304 | air | patent element 126, back |
| 16 | sphere | -400.4276 | -25.8769 | SiO2 | patent element 128, front |
| 17 | sphere | 458.506 | -2 | air | patent element 128, back |
| 18 | sphere | -818.0922 | -27.5927 | CaF2 | patent element 130, front |
| 19 | sphere | -168.5034 | -20.5014 | air | patent element 130, back |
| 20 | sphere | infinity | -91.7553 | SiO2 | patent element 132, front |
| 21 | sphere | infinity | 91.7553 | mirror | patent element 132, back, mirror 138, flat, diagonal of the beam splitter cube, drawn straight |
| 22 | sphere | infinity | 2 | air | patent element 132, back |
| 23 | sphere | infinity | 6 | SiO2 | patent element 134, front |
| 24 | sphere | infinity | 18.1636 | air | patent element 134, back |
| 25 | even asphere | -348.7431297603 | -18.1636 | mirror | mirror 136, stop |
| 26 | sphere | infinity | -6 | SiO2 | patent element 134, front |
| 27 | sphere | infinity | -2 | air | patent element 134, back |
| 28 | sphere | infinity | -91.7553 | SiO2 | patent element 132, front |
| 29 | sphere | infinity | -70 | SiO2 | patent element 132, back, front of patent element 132 |
| 30 | sphere | infinity | -2 | air | patent element 132, back |
| 31 | sphere | infinity | -4.5 | SiO2 | patent element 140, front |
| 32 | sphere | infinity | -0.5 | air | patent element 140, back |
| 33 | sphere | -112.0665 | -21.4866 | SiO2 | patent element 142, front |
| 34 | sphere | -597.6805 | -0.5 | air | patent element 142, back |
| 35 | sphere | -116.3137 | -24.094 | CaF2 | patent element 144, front |
| 36 | sphere | 282.314 | -13.7306 | SiO2 | patent element 144, back, front of patent element 146 |
| 37 | sphere | -66.5293 | -2.6346 | air | patent element 146, back |
| 38 | sphere | -77.2627 | -17.9594 | SiO2 | patent element 148, front |
| 39 | sphere | -374.48 | -0.5452 | air | patent element 148, back |
| 40 | sphere | -130.1381 | -20.8147 | SiO2 | patent element 150, front |
| 41 | sphere | -57.1295 | -6.1425 | CaF2 | patent element 150, back, front of patent element 152 |
| 42 | sphere | -7305.8777 | -4 | air | patent element 152, back |
| 43 | sphere | infinity |  |  | image |

Index at 193.3 nm: SiO2 (fused silica) 1.56029, CaF2 (calcium fluoride) 1.50124. A mirror sends the
light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 25 | 0 | -1.92013E-09 | -3.5084E-14 | 2.95934E-19 | -1.10495E-22 | 9.03439E-27 | -1.39494E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | -4 | mm | 0.03 | printed | the last thickness of the table |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glass and prints no index. The index 1.56029 of fused silica and 1.50124 of
  calcium fluoride at 193.3 nm follow from the usual dispersion formulas (Malitson).
- With these indices the light on the axis meets within 2.3 waves and the image is off by 0.022 mm.
  With 1.5608 and 1.5020, values that were in use at the time, it is 0.4 waves and the image lies
  exactly at the printed distance. So the table is right and only the index of the designers was a
  little different.
- Field: the table prints a diameter of 26.4992 mm for the image, and the patent speaks of a field
  of 26 x 5 mm. Four times half of that diameter is the height on the mask.
- The stop is close to the concave mirror. The table prints it in the row of the mirror, with a
  diameter of 188.568 mm.
- A concave mirror behind a beam splitter cube: the light passes the cube twice and is turned to the
  side the second time. The table is drawn straight, without the angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
