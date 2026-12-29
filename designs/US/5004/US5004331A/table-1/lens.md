# Catadioptric projector lens for flight simulator domes, 112 degrees

- lens: US5004331A/table-1
- source: US5004331A
- example: Table 1, FIGS. 1, 2 and 6, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 8.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projector for the dome of a flight simulator, by GE, from the patent "Catadioptric projector,
catadioptric projection system and process". A tilting mirror in front of the lens sends a narrow
parallel laser picture into it. The lens and two curved mirrors make the angle about six times
larger, so that the small picture can be put anywhere in a field of 112 degrees. The light leaves
through a small opening in one of the mirrors and is parallel again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 46.99 in front of surface 1.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 12.7 mm for
  drawings.
- Half field: 8.4 degrees.
- Image plane: none, the light leaves parallel. The last thickness is the distance to the opening in
  the spherical mirror, the exit pupil.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 213.614 | 15.24 | 1.586/61.04 |  |
| 2 | sphere | -96.52 | 0.4064 | air |  |
| 3 | sphere | -95.25 | 11.43 | 1.613/44.30 |  |
| 4 | sphere | infinity | 72.0852 | air |  |
| 5 | sphere | 187.6679 | 12.7 | 1.607/56.65 |  |
| 6 | sphere | infinity | 13.208 | 1.609/46.44 |  |
| 7 | sphere | 187.6679 | 3.9116 | air |  |
| 8 | sphere | infinity | 96.52 | 1.517/64.17 | cube that combines the beams |
| 9 | sphere | infinity | 82.296 | air |  |
| 10 | sphere | 86.4616 | 28.321 | 1.651/55.89 |  |
| 11 | sphere | -248.7168 | 5.1562 | air |  |
| 12 | sphere | -226.1362 | 23.241 | 1.648/33.85 |  |
| 13 | even asphere | 157.48 | 43.6372 | air |  |
| 14 | sphere | -42.5704 | 10.4902 | 1.626/35.70 |  |
| 15 | sphere | -102.7684 | 29.7688 | 1.603/60.60 |  |
| 16 | sphere | -68.8848 | 4.2164 | air |  |
| 17 | sphere | 135.5344 | 10.16 | 1.762/26.53 |  |
| 18 | sphere | 111.2266 | 25.4 | 1.603/60.60 |  |
| 19 | sphere | -171.6532 | 10.4648 | air |  |
| 20 | sphere | infinity | 10.16 | 1.689/31.18 |  |
| 21 | sphere | 86.4616 | 24.13 | 1.603/60.60 |  |
| 22 | sphere | -270.7386 | 4.1148 | air |  |
| 23 | sphere | 101.5746 | 15.5702 | 1.603/60.60 |  |
| 24 | sphere | infinity | 7.8232 | 1.689/31.18 |  |
| 25 | sphere | 196.0372 | 26.0096 | air |  |
| 26 | sphere | 57.8358 | 21.1836 | 1.589/61.27 |  |
| 27 | sphere | 88.4682 | 204.3176 | air |  |
| 28 | sphere | -1543.812 | -194.1068 | mirror | spherical mirror, 33 in the drawing |
| 29 | even asphere | 274.2184 | 194.1068 | mirror | aspheric mirror, 18 in the drawing |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.88954 | 3.79659E-07 | -1.9605E-10 | 1.62209E-13 | -2.44449E-17 |
| 29 | -0.16392 | 1.56215E-09 | -4.6272E-14 | -3.36763E-19 | 1.14684E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| output_angle | angle of the chief ray behind the last mirror | input angle 8.4 degrees | 56 | degrees | 1 | printed | Table 2 and text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths: the table is in inches (the text gives the mirror at 1.85 inches). They are multiplied by
  25.4 here, and the aspheric terms are converted.
- Misprint: the patent prints R2 = 3.800 for the back of the first lens. With -3.800 parallel light
  leaves the system parallel at every angle, as it must, and the largest angle comes out as printed.
  With +3.800 it does not. So the minus sign is added.
- Field: the patent says that the mirror in front of the lens turns by 4.2 degrees each way. A
  mirror turns the light by twice its own angle, so 8.4 degrees enter the lens. The calculated angle
  behind the lens is 55.65 degrees, and the patent gives 56 degrees.
- Conic constants: 0.88954 and -0.16392 are the usual K. Read as 1 + K, the largest angle would be
  41 degrees.
- In the real projector the spherical mirror is tilted by 3.45 degrees and the aspheric one by 6.9
  degrees, so that the light passes the hole. The table is drawn straight here.
- Aperture: the patent gives an exit pupil of 0.5 inch as the goal and 0.4 inch as measured. The
  table does not say how wide the beam is that enters.
- The table was read by an AI from the text of the patent and traced before it was taken.
