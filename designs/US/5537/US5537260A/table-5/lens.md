# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.6

- lens: US5537260A/table-5
- source: US5537260A
- example: Table 5, FIG. 5, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: fused silica, index calculated
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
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

- Object at a distance of 62.7514 from surface 1.
- Stop: surface 23, diameter 143.503.
- Numerical aperture at the object 0.15.
- Field: object heights up to 53.
- Image: surface 41, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -136.1154 | 16.83 | SiO2 | patent element 512, front |
| 2 | sphere | -152.5295 | 4.5206 | air | patent element 512, back |
| 3 | sphere | -270.1396 | 20.5341 | SiO2 | patent element 514, front |
| 4 | sphere | -191.8742 | 90.8476 | air | patent element 514, back |
| 5 | sphere | -188.9 | 17.5 | SiO2 | patent element 516, front |
| 6 | sphere | -284.7476 | 2.97 | air | patent element 516, back |
| 7 | sphere | 433.8174 | 25.8293 | SiO2 | patent element 518, front |
| 8 | sphere | -841.5599 | 149.4549 | air | patent element 518, back |
| 9 | sphere | infinity | -61 | mirror | mirror 520, flat, turns the light by 90 degrees, drawn straight |
| 10 | sphere | -190.3251 | -34.4584 | SiO2 | patent element 522, front |
| 11 | sphere | -8413.4836 | -51.5487 | air | patent element 522, back |
| 12 | sphere | 690.5706 | -11.88 | SiO2 | patent element 524, front |
| 13 | sphere | -146.4997 | -10.6267 | air | patent element 524, back |
| 14 | sphere | -265.9886 | -24.1851 | SiO2 | patent element 526, front |
| 15 | sphere | 1773.5314 | -1.5 | air | patent element 526, back |
| 16 | sphere | -244.9899 | -11.88 | SiO2 | patent element 528, front |
| 17 | sphere | -142.8558 | -21.6411 | air | patent element 528, back |
| 18 | sphere | infinity | -71.28 | SiO2 | patent element 530, front |
| 19 | sphere | infinity | 71.28 | mirror | patent element 530, back, mirror 536, flat, diagonal of the beam splitter cube, drawn straight |
| 20 | sphere | infinity | 1.98 | air | patent element 530, back |
| 21 | sphere | infinity | 5.94 | SiO2 | patent element 532, front |
| 22 | sphere | infinity | 18.5263 | air | patent element 532, back |
| 23 | even asphere | -306.7531710609 | -18.5263 | mirror | mirror 534, stop |
| 24 | sphere | infinity | -5.94 | SiO2 | patent element 532, front |
| 25 | sphere | infinity | -1.98 | air | patent element 532, back |
| 26 | sphere | infinity | -71.28 | SiO2 | patent element 530, front |
| 27 | sphere | infinity | -60.4 | SiO2 | patent element 530, back, front of patent element 530 |
| 28 | sphere | infinity | -1.98 | air | patent element 530, back |
| 29 | sphere | infinity | -4.455 | SiO2 | patent element 538, front |
| 30 | sphere | infinity | -1.188 | air | patent element 538, back |
| 31 | sphere | -127.4561 | -13.0104 | SiO2 | patent element 540, front |
| 32 | sphere | -1398.8019 | -1.188 | air | patent element 540, back |
| 33 | sphere | -98.8795 | -12.2874 | SiO2 | patent element 542, front |
| 34 | sphere | -424.1302 | -1.188 | air | patent element 542, back |
| 35 | sphere | -132.0104 | -17.8706 | SiO2 | patent element 544, front |
| 36 | sphere | -70.9574 | -3.1246 | air | patent element 544, back |
| 37 | sphere | -123.1071 | -19.9496 | SiO2 | patent element 546, front |
| 38 | sphere | -585.4471 | -0.198 | air | patent element 546, back |
| 39 | sphere | -137.8349 | -6.0885 | SiO2 | patent element 548, front |
| 40 | sphere | -292.6179 | -4 | air | patent element 548, back |
| 41 | sphere | infinity |  |  | image |

Index at 248.4 nm: SiO2 (fused silica) 1.50833. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -6.91799E-10 | 5.26952E-15 | 6.10046E-19 | 1.59429E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | -4 | mm | 0.002 | printed | the last thickness of the table |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.007 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glass and prints no index. The index 1.50833 of fused silica at 248.4 nm
  follows from the usual dispersion formula (Malitson).
- The light on the axis meets within 0.02 waves at NA 0.6, and the image lies at the printed
  distance, so the whole table is right.
- The table names a decenter at the flat mirror and at the cube, without a size.
- Field: the table prints a diameter of 26.5 mm for the image, and the patent speaks of a field of
  26 x 5 mm. Four times half of that diameter is the height on the mask.
- The stop is close to the concave mirror. The table prints it in the row of the mirror, with a
  diameter of 143.503 mm.
- A concave mirror behind a beam splitter cube: the light passes the cube twice and is turned to the
  side the second time. The table is drawn straight, without the angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
