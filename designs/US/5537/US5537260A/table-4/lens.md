# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.63

- lens: US5537260A/table-4
- source: US5537260A
- example: Table 4, FIG. 4, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: fused silica, index calculated
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.63
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for step-and-scan machines that print computer chips with a krypton fluoride laser,
by SVG Lithography Systems, from the patent "Catadioptric optical reduction system with high
numerical aperture". Lenses, a flat mirror and more lenses send the light through a beam splitter
cube to an aspheric concave mirror. On the way back the cube sends it to the last lenses, which
focus it on the wafer. The lenses are of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 248.4 nm, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 63.3853 from surface 1.
- Stop: surface 23, diameter 149.639.
- Numerical aperture at the object 0.1575.
- Field: not given.
- Image: surface 41, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -183.5661 | 17 | SiO2 | patent element 412, front |
| 2 | sphere | -215.7867 | 46.6205 | air | patent element 412, back |
| 3 | sphere | -601.1535 | 21.4839 | SiO2 | patent element 414, front |
| 4 | sphere | -230.9702 | 68.8075 | air | patent element 414, back |
| 5 | sphere | -195.1255 | 15 | SiO2 | patent element 416, front |
| 6 | sphere | -345.451 | 3 | air | patent element 416, back |
| 7 | sphere | 435.8058 | 24.9351 | SiO2 | patent element 418, front |
| 8 | sphere | -1045.1785 | 130 | air | patent element 418, back |
| 9 | sphere | infinity | -64.5 | mirror | mirror 420, flat, turns the light by 90 degrees, drawn straight |
| 10 | sphere | -210.791 | -43.1418 | SiO2 | patent element 422, front |
| 11 | sphere | 380.1625 | -15.8065 | air | patent element 422, back |
| 12 | sphere | 300.1724 | -12 | SiO2 | patent element 424, front |
| 13 | sphere | -123.4555 | -3.8871 | air | patent element 424, back |
| 14 | sphere | -126.8951 | -41.3263 | SiO2 | patent element 426, front |
| 15 | sphere | 972.6391 | -1.5 | air | patent element 426, back |
| 16 | sphere | -626.4905 | -12 | SiO2 | patent element 428, front |
| 17 | sphere | -116.6456 | -31.8384 | air | patent element 428, back |
| 18 | sphere | infinity | -74 | SiO2 | patent element 430, front |
| 19 | sphere | infinity | 74 | mirror | patent element 430, back, mirror 436, flat, diagonal of the beam splitter cube, drawn straight |
| 20 | sphere | infinity | 2 | air | patent element 430, back |
| 21 | sphere | infinity | 6 | SiO2 | patent element 432, front |
| 22 | sphere | infinity | 14.4638 | air | patent element 432, back |
| 23 | even asphere | -300.6488001106 | -14.4638 | mirror | mirror 434, stop |
| 24 | sphere | infinity | -6 | SiO2 | patent element 432, front |
| 25 | sphere | infinity | -2 | air | patent element 432, back |
| 26 | sphere | infinity | -74 | SiO2 | patent element 430, front |
| 27 | sphere | infinity | -61 | SiO2 | patent element 430, back, front of patent element 430 |
| 28 | sphere | infinity | -2 | air | patent element 430, back |
| 29 | sphere | infinity | -4.5 | SiO2 | patent element 438, front |
| 30 | sphere | infinity | -1.2 | air | patent element 438, back |
| 31 | sphere | -157.8776 | -13.7501 | SiO2 | patent element 440, front |
| 32 | sphere | 2282.2178 | -1.2 | air | patent element 440, back |
| 33 | sphere | -94.0059 | -13.485 | SiO2 | patent element 442, front |
| 34 | sphere | -466.6659 | -1.2 | air | patent element 442, back |
| 35 | sphere | -147.2485 | -22.2075 | SiO2 | patent element 444, front |
| 36 | sphere | -77.8924 | -3.2091 | air | patent element 444, back |
| 37 | sphere | -159.288 | -13.8321 | SiO2 | patent element 446, front |
| 38 | sphere | -519.485 | -0.2 | air | patent element 446, back |
| 39 | sphere | -129.3683 | -6.15 | SiO2 | patent element 448, front |
| 40 | sphere | -426.735 | -4 | air | patent element 448, back |
| 41 | sphere | infinity |  |  | image |

Index at 248.4 nm: SiO2 (fused silica) 1.50833. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -4.32261E-10 | 3.50228E-14 | 7.13264E-19 | 2.73587E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | -4 | mm | 0.002 | printed | the last thickness of the table |
| na_image | numerical aperture at the image | axis | 0.63 |  | 0.007 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glass and prints no index. The index 1.50833 of fused silica at 248.4 nm
  follows from the usual dispersion formula (Malitson).
- The light on the axis meets within 0.02 waves at NA 0.63, and the image lies at the printed
  distance, so the whole table is right.
- The claims print the space behind element 414 as 68.8705, the description as 68.8075. The value of
  the description is used, because it puts the image at the printed distance.
- The table names a decenter at the flat mirror and at the cube, without a size.
- Field: the table prints no diameter of the image. The other examples of the patent have 26.5 mm,
  53 mm of height on the mask, and the first aperture of 122.8436 mm is not far from theirs.
- The stop is close to the concave mirror. The table prints it in the row of the mirror, with a
  diameter of 149.639 mm.
- A concave mirror behind a beam splitter cube: the light passes the cube twice and is turned to the
  side the second time. The table is drawn straight, without the angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
