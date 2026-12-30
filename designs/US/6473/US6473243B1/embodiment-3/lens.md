# Lithography lens with mirrors, 157 nm, NA 0.75, table 3

- lens: US6473243B1/embodiment-3
- source: US6473243B1
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Catadioptric imaging system and a projection exposure apparatus provided with said imaging system".
Two mirrors with a hole in the middle fold the light on one straight axis. The light passes some
surfaces near the mirrors more than once, and the table lists each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 212.4984 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.2.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 271.184 | 55.119 | 1.5600000 |  |
| 2 | sphere | -1813.8535 | 292.858 | air |  |
| 3 | even asphere | 311.8049 | 27.9307 | 1.5600000 |  |
| 4 | sphere | -5255.1075 | 1 | air |  |
| 5 | sphere | 152.8546 | 25.0365 | 1.5600000 |  |
| 6 | even asphere | 216.9976 | 40.6 | air |  |
| 7 | sphere | infinity | 11.5638 | air | stop |
| 8 | even asphere | -6722.7061 | 18.6098 | 1.5600000 |  |
| 9 | sphere | 161.3409 | 42.0666 | air |  |
| 10 | even asphere | 423.2188 | 60 | 1.5600000 |  |
| 11 | sphere | -178.2896 | 146.6461 | air |  |
| 12 | sphere | -744.067 | 54.2587 | 1.5600000 |  |
| 13 | even asphere | -142.1914 | 16.5488 | air |  |
| 14 | sphere | 278.3048 | 50.6377 | 1.5600000 |  |
| 15 | even asphere | 2290.2523 | 63.5676 | air |  |
| 16 | sphere | -13600 | 35.323 | 1.5600000 |  |
| 17 | even asphere | 7183.0248 | 266.399 | air |  |
| 18 | even asphere | -951.7953 | 30.2109 | 1.5600000 |  |
| 19 | sphere | -4911.6877 | -30.2109 | mirror |  |
| 20 | even asphere | -951.7953 | -226.399 | air |  |
| 21 | sphere | 344.7892 | 226.399 | mirror |  |
| 22 | even asphere | -951.7953 | 30.2109 | 1.5600000 |  |
| 23 | sphere | -4911.6877 | 10 | air |  |
| 24 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.131E-09 | -4.86836E-14 | 5.18033E-19 | -2.34891E-23 | 0 | 0 |
| 3 | 0 | -1.61517E-07 | -1.25518E-12 | 1.97882E-16 | 5.26274E-21 | -6.29521E-25 | 0 |
| 6 | 0 | -1.23619E-07 | 3.70374E-12 | 6.92531E-16 | -5.14929E-20 | 9.15839E-26 | 0 |
| 8 | 0 | -7.87222E-08 | -5.25993E-12 | 6.65324E-17 | -2.77521E-21 | -2.07292E-24 | 0 |
| 10 | 0 | 2.83109E-08 | 1.39256E-12 | -1.14067E-16 | 1.60286E-22 | 0 | 0 |
| 13 | 0 | 6.81342E-08 | -4.96671E-13 | 2.11714E-16 | -9.2387E-21 | 7.74512E-25 | 0 |
| 15 | 0 | -3.65549E-08 | 3.60552E-12 | -3.34833E-16 | -5.30167E-20 | 0 | 0 |
| 17 | 0 | -2.4658E-08 | 1.69228E-12 | 1.62175E-16 | -2.27785E-19 | 5.70974E-35 | 0 |
| 18 | 16.818076 | 8.20688E-09 | -2.48038E-14 | -8.45982E-19 | 8.17477E-23 | -1.96463E-27 | 2.43799E-32 |
| 20 | 16.818076 | 8.20688E-09 | -2.48038E-14 | -8.45982E-19 | 8.17477E-23 | -1.96463E-27 | 2.43799E-32 |
| 22 | 16.818076 | 8.20688E-09 | -2.48038E-14 | -8.45982E-19 | 8.17477E-23 | -1.96463E-27 | 2.43799E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 16 is printed as -4911.6877. -13600 is used. It is a copy of the
  radius of surface 19, in both patents. The value here is calculated: with it the magnification is
  the printed 0.25, the image distance is the printed 10.0000, and the light on the axis meets in
  one point.
- Misprint: the term C_10 of surface 13 is printed as -9.23870 x 10^-22. -9.23870 x 10^-21 is used.
  US6639734B2, a second patent with the same tables, has it so.
- The term C_12 of surface 17 is printed as 5.70974 x 10^-35 in both patents. This is so small that
  it does nothing; the exponent may be wrong.
- Field: the image field has a diameter of 26.4 mm.
- With this correction the path difference on the axis at NA 0.75 is 0.014 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
