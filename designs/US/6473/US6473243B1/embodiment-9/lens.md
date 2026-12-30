# Lithography lens with mirrors, 157 nm, NA 0.75, table 9

- lens: US6473243B1/embodiment-9
- source: US6473243B1
- example: Table 9, in text.md
- type: lithography, mirrors and lenses
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.157624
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

- Object at a distance of 75.8647 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.2.
- Image: surface 40, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -138.865 | 40 | 1.559238 |  |
| 2 | even asphere | -178.8588 | 12.1586 | air |  |
| 3 | sphere | -391.5927 | 40 | 1.559238 |  |
| 4 | sphere | -130.5445 | 12.6974 | air |  |
| 5 | sphere | -1084.4149 | 40 | 1.559238 |  |
| 6 | even asphere | -200 | 1 | air |  |
| 7 | sphere | 17587.7644 | 20.5646 | 1.559238 |  |
| 8 | even asphere | 288.1756 | 170.5608 | air |  |
| 9 | even asphere | -1672.995 | 40 | 1.559238 |  |
| 10 | sphere | -281.6585 | 53.0696 | air |  |
| 11 | even asphere | 2601.8744 | 20 | 1.559238 |  |
| 12 | sphere | -882.4457 | 6.8108 | air |  |
| 13 | sphere | infinity | 8.2949 | air | stop |
| 14 | even asphere | 862.41 | 40 | 1.559238 |  |
| 15 | sphere | 279.704 | 1 | air |  |
| 16 | even asphere | 200.9038 | 37.7536 | 1.559238 |  |
| 17 | sphere | -24029.7696 | 33.4585 | air |  |
| 18 | even asphere | 1180.0586 | 40 | 1.559238 |  |
| 19 | sphere | 182.3363 | 1 | air |  |
| 20 | even asphere | 147.6961 | 39.7606 | 1.559238 |  |
| 21 | sphere | -23525.3704 | 16.84 | air |  |
| 22 | sphere | 1074.5932 | 39.609 | 1.559238 |  |
| 23 | even asphere | 3065.3181 | 3.6505 | air |  |
| 24 | even asphere | 1780.4798 | 20 | 1.559238 |  |
| 25 | sphere | 867.2991 | 43.176 | air |  |
| 26 | sphere | 488.6712 | 29.7592 | 1.559238 |  |
| 27 | sphere | -250 | 1 | air |  |
| 28 | even asphere | 652.1667 | 24.0002 | 1.559238 |  |
| 29 | sphere | -250 | 1 | air |  |
| 30 | sphere | -508.1135 | 40 | 1.559238 |  |
| 31 | even asphere | -195.7954 | 1 | air |  |
| 32 | sphere | -662.4741 | 20 | 1.559238 |  |
| 33 | sphere | -258.5729 | 72.4163 | air |  |
| 34 | sphere | -143.5452 | 20 | 1.559238 |  |
| 35 | sphere | 114.3829 | 15 | air |  |
| 36 | sphere | 436.0719 | 290.6011 | air |  |
| 37 | even asphere | -2770.8948 | -290.6011 | mirror |  |
| 38 | sphere | 436.0719 | 290.6011 | mirror |  |
| 39 | even asphere | -2770.8948 | 13 | air |  |
| 40 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.3991E-07 | 4.0015E-12 | 3.5814E-16 | 2.6293E-20 | -7.5676E-24 | 3.1558E-28 |
| 6 | 0 | 5.1509E-08 | -5.6993E-12 | 7.4009E-17 | -1.0761E-20 | 1.2317E-24 | -3.9961E-29 |
| 8 | 0 | -1.1026E-07 | 1.461E-12 | 2.9376E-16 | -9.3449E-21 | -1.8853E-25 | 1.7087E-30 |
| 9 | 0 | -1.574E-07 | -2.586E-11 | -1.4744E-15 | -2.5569E-19 | 3.1809E-24 | -6.7776E-27 |
| 11 | 0 | 2.154E-08 | 5.9335E-11 | 1.1166E-16 | -4.9143E-19 | 4.7574E-23 | 7.5819E-28 |
| 14 | 0 | -6.8114E-09 | -4.9305E-11 | 8.9448E-16 | -5.2007E-20 | -6.902E-23 | 3.8255E-27 |
| 16 | 0 | -5.7478E-08 | -8.1295E-12 | -3.5513E-15 | -6.3355E-19 | 7.6282E-23 | -3.709E-26 |
| 18 | 0 | -6.5369E-08 | 9.5726E-12 | 5.8529E-15 | 5.9762E-20 | 6.1398E-24 | -9.6136E-27 |
| 20 | 0 | -1.6135E-08 | 1.2448E-11 | -2.7569E-15 | 2.181E-19 | 1.2477E-24 | -4.7232E-27 |
| 23 | 0 | 7.8083E-09 | 1.2104E-11 | 2.9461E-15 | -2.1647E-20 | 3.1859E-23 | 3.7037E-27 |
| 24 | 0 | -6.1057E-08 | -1.3001E-11 | 1.7148E-15 | -1.9337E-19 | 1.514E-23 | 7.5042E-28 |
| 28 | 0 | -7.1641E-08 | 9.5614E-12 | 7.2067E-16 | 3.0907E-20 | -7.4253E-24 | 1.4707E-28 |
| 31 | 0 | 3.0509E-08 | 8.0986E-12 | 4.952E-16 | 9.3365E-20 | -1.6508E-23 | 2.8405E-27 |
| 37 | 0 | 1.2052E-09 | -3.9716E-16 | -7.0721E-20 | 6.5028E-25 | -2.3785E-30 | 1.6673E-35 |
| 39 | 0 | 1.2052E-09 | -3.9716E-16 | -7.0721E-20 | 6.5028E-25 | -2.3785E-30 | 1.6673E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 1 is printed as -138.86.50. -138.8650 is used. US6639734B2, a
  second patent with the same tables, has it so.
- Surfaces 36 and 39 are the holes in the two mirrors. They have no glass and do nothing.
- Edge: the aspheric terms have five digits. At the edge of the field, 13.2 mm, the outermost rays
  of the full opening miss the image by up to 0.2 mm; up to NA 0.6 all rays meet within 0.0003 mm.
- Field: the image field has a diameter of 26.4 mm.
- With this correction the path difference on the axis at NA 0.75 is 0.11 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
