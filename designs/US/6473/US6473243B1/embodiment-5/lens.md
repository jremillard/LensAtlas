# Lithography lens with mirrors, 157 nm, NA 0.75, table 5

- lens: US6473243B1/embodiment-5
- source: US6473243B1
- example: Table 5, in text.md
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

- Object at a distance of 185.8256 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 8.2.
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 169.7986 | 25.12 | 1.5600000 |  |
| 2 | sphere | 828.2434 | 248.638 | air |  |
| 3 | even asphere | 419.3057 | 17.377 | 1.5600000 |  |
| 4 | sphere | -358.6668 | 1 | air |  |
| 5 | sphere | 99.9661 | 38.596 | 1.5600000 |  |
| 6 | even asphere | 141.0006 | 11.462 | air |  |
| 7 | even asphere | 64162.6646 | 15 | 1.5600000 |  |
| 8 | sphere | 156.1861 | 10.033 | air |  |
| 9 | sphere | infinity | 115.356 | air | stop |
| 10 | even asphere | 126.7181 | 39.667 | 1.5600000 |  |
| 11 | sphere | 140.6882 | 48.857 | air |  |
| 12 | sphere | 360.0217 | 32.301 | 1.5600000 |  |
| 13 | even asphere | -111.163 | 60.049 | air |  |
| 14 | sphere | 168.2754 | 60 | 1.5600000 |  |
| 15 | even asphere | 188.7785 | 14.271 | air |  |
| 16 | sphere | infinity | 253.659 | air |  |
| 17 | sphere | 1763.6223 | 39.73 | 1.5600000 |  |
| 18 | even asphere | 604.2607 | 12.936 | air |  |
| 19 | sphere | infinity | -12.936 | mirror |  |
| 20 | even asphere | 604.2607 | -39.73 | 1.5600000 |  |
| 21 | sphere | 1763.6223 | -213.659 | air |  |
| 22 | sphere | 341.671 | 213.659 | mirror |  |
| 23 | sphere | 1763.6226 | 39.73 | 1.5600000 |  |
| 24 | even asphere | 604.2607 | 25.936 | air |  |
| 25 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.7764E-08 | -3.15876E-13 | -4.58542E-18 | -4.33089E-22 | 0 | 0 |
| 3 | 0 | -2.26166E-07 | 6.74494E-13 | 2.78902E-16 | -8.28386E-21 | -1.96187E-26 | 0 |
| 6 | 0 | -1.79523E-07 | 3.3689E-11 | 2.84625E-15 | -3.81299E-19 | 4.9439E-23 | 0 |
| 7 | 0 | 1.11972E-07 | -5.67876E-12 | 4.12815E-16 | 5.65399E-20 | -2.14735E-23 | 0 |
| 10 | 0 | -5.63527E-08 | 3.24172E-13 | -5.77177E-17 | 5.45422E-21 | 0 | 0 |
| 13 | 0 | 1.28904E-07 | 2.37711E-12 | 3.46806E-16 | -1.34551E-22 | 2.4404E-24 | 0 |
| 15 | 0 | -5.43671E-08 | 4.63484E-12 | 1.53536E-14 | -1.26491E-17 | 0 | 0 |
| 18 | 0 | -9.80093E-09 | 1.49653E-14 | 9.52668E-18 | -5.35859E-22 | 1.5278E-26 | -1.91921E-31 |
| 20 | 0 | -9.80093E-09 | 1.49653E-14 | 9.52668E-18 | -5.35859E-22 | 1.5278E-26 | -1.91921E-31 |
| 24 | 0 | -9.80093E-09 | 1.49653E-14 | 9.52668E-18 | -5.35859E-22 | 1.5278E-26 | -1.91921E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the term C_6 of the surfaces 18, 20 and 24 is printed as 1.49563 x 10^-14. 1.49653 x
  10^-14 is used. US6639734B2, a second patent with the same tables, has it so.
- Misprint: the term C_10 of the surfaces 18, 20 and 24 is printed as 5.35859 x 10^-22. -5.35859 x
  10^-22 is used. US6639734B2, a second patent with the same tables, has the minus sign.
- Misprint: the term C_14 of the surfaces 18, 20 and 24 is printed as 1.91921 x 10^-31. -1.91921 x
  10^-31 is used. US6639734B2, a second patent with the same tables, has the minus sign.
- Object distance: not printed. With 185.8256 the magnification is the printed 0.25, and the image
  then lies at the printed 25.936 behind the last surface.
- Surface 3: C_10 is taken as printed here, -8.28386 x 10^-21. US6639734B2 prints -2.28386 x 10^-21,
  with which the path difference on the axis is 5.6 wavelengths.
- Field: the image field has a diameter of 16.4 mm.
- With this correction the path difference on the axis at NA 0.75 is 0.11 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
