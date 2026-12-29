# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.7

- lens: US5537260A/table-1
- source: US5537260A
- example: Table 1, FIG. 1, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: fused silica, index calculated
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- object_field_mm: 106.0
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
- Stop: surface 23, diameter 188.065.
- Numerical aperture at the object 0.175.
- Field: object heights up to 53.
- Image: surface 41, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -158.7745 | 15 | SiO2 | patent element 12, front |
| 2 | sphere | -177.888 | 36.113 | air | patent element 12, back |
| 3 | sphere | -556.6911 | 22.2126 | SiO2 | patent element 14, front |
| 4 | sphere | -202.0072 | 38.7188 | air | patent element 14, back |
| 5 | sphere | -183.7199 | 15 | SiO2 | patent element 16, front |
| 6 | sphere | -558.8803 | 10.0674 | air | patent element 16, back |
| 7 | sphere | 427.2527 | 28.801 | SiO2 | patent element 18, front |
| 8 | sphere | -612.245 | 132.332 | air | patent element 18, back |
| 9 | sphere | infinity | -74 | mirror | mirror 20, flat, turns the light by 90 degrees, drawn straight |
| 10 | sphere | -240.481 | -33.3135 | SiO2 | patent element 22, front |
| 11 | sphere | 2050.9592 | -29.3434 | air | patent element 22, back |
| 12 | sphere | 421.7829 | -12 | SiO2 | patent element 24, front |
| 13 | sphere | -145.6176 | -4.2326 | air | patent element 24, back |
| 14 | sphere | -150.4759 | -46.5091 | SiO2 | patent element 26, front |
| 15 | sphere | 472.0653 | -2 | air | patent element 26, back |
| 16 | sphere | -1472.279 | -15 | SiO2 | patent element 28, front |
| 17 | sphere | -138.2223 | -27.206 | air | patent element 28, back |
| 18 | sphere | infinity | -91.8186 | SiO2 | patent element 30, front |
| 19 | sphere | infinity | 91.8186 | mirror | patent element 30, back, mirror 36, flat, diagonal of the beam splitter cube, drawn straight |
| 20 | sphere | infinity | 2 | air | patent element 30, back |
| 21 | sphere | infinity | 6 | SiO2 | patent element 32, front |
| 22 | sphere | infinity | 17.9918 | air | patent element 32, back |
| 23 | even asphere | -345.9597095322 | -17.9918 | mirror | mirror 34, stop |
| 24 | sphere | infinity | -6 | SiO2 | patent element 32, front |
| 25 | sphere | infinity | -2 | air | patent element 32, back |
| 26 | sphere | infinity | -91.8186 | SiO2 | patent element 30, front |
| 27 | sphere | infinity | -70 | SiO2 | patent element 30, back, front of patent element 30 |
| 28 | sphere | infinity | -2 | air | patent element 30, back |
| 29 | sphere | infinity | -4.5 | SiO2 | patent element 38, front |
| 30 | sphere | infinity | -0.75 | air | patent element 38, back |
| 31 | sphere | -175.133 | -17.7754 | SiO2 | patent element 40, front |
| 32 | sphere | 1737.4442 | -0.75 | air | patent element 40, back |
| 33 | sphere | -108.8178 | -18.2407 | SiO2 | patent element 42, front |
| 34 | sphere | -580.137 | -0.75 | air | patent element 42, back |
| 35 | sphere | -202.2637 | -31.1216 | SiO2 | patent element 44, front |
| 36 | sphere | -86.6025 | -2.3507 | air | patent element 44, back |
| 37 | sphere | -122.1235 | -17.9476 | SiO2 | patent element 46, front |
| 38 | sphere | -488.7122 | -0.2 | air | patent element 46, back |
| 39 | sphere | -160.8506 | -6.15 | SiO2 | patent element 48, front |
| 40 | sphere | -360.1907 | -4 | air | patent element 48, back |
| 41 | sphere | infinity |  |  | image |

Index at 248.4 nm: SiO2 (fused silica) 1.50833. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 23 | 0 | 6.08975E-11 | 2.64378E-14 | 9.82237E-19 | 7.98056E-23 | -5.96805E-27 | 4.85179E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | -4 | mm | 0.002 | printed | the last thickness of the table |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glass and prints no index. The index 1.50833 of fused silica at 248.4 nm
  follows from the usual dispersion formula (Malitson).
- The patent prints B of the asphere (the term of r^6) as 2.64378 x 10^14. The minus sign of the
  exponent is missing. It is 10^-14 here. With it the light on the axis meets within 0.05 waves at
  NA 0.7, and the image lies at the printed distance, so the whole table is right.
- Field: the table prints a diameter of 26.5019 mm for the image, and the patent speaks of a field
  of 26 x 5 mm. Four times half of that diameter is the height on the mask.
- The stop is close to the concave mirror. The table prints it in the row of the mirror, with a
  diameter of 188.065 mm.
- A concave mirror behind a beam splitter cube: the light passes the cube twice and is turned to the
  side the second time. The table is drawn straight, without the angles.
- The patent has a third example for 365 nm with seven special glasses of Ohara. It prints no index
  for them, and no table with their index at 365 nm was at hand, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
