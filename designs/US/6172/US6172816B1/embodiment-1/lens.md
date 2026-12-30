# Projection lens for a reflecting liquid crystal panel, 8 elements, 18 mm, 26x

- lens: US6172816B1/embodiment-1
- source: US6172816B1
- example: Tables 2 and 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- magnification: 26.25
- numerical_aperture: 0.1786
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens by Duke University for a television with a reflecting liquid crystal panel.
Light from the panel goes through a glass cube that splits the colors, a rear lens group, a tilted
reflecting polarizer and a front lens group to the screen, 26 times larger.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a list of surfaces with two tilts and one shift. The distances behind the
  polarizer follow from them.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 0.0001 from surface 1.
- Stop: surface 19, diameter 16.
- Numerical aperture at the object 0.1786.
- Fields, object height in mm, as (x, y): (0, 0), (0, 10.3), (0, -10.3), (10.3, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.1 | 1.50847 / 61.19 | on the imager, cover plate, surface OBJECT in the patent |
| 2 | sphere | infinity | 0.8 | air | surface S1 in the patent |
| 3 | sphere | infinity | 40 | 1.5168 / 64.17 | cube that splits the colors, surface S2 in the patent |
| 4 | sphere | infinity | 1.5 | air | surface S3 in the patent |
| 5 | sphere | infinity | 2.5 | 1.78472 / 25.76 | surface S4 in the patent |
| 6 | sphere | 58.57127 | 8.8 | 1.58913 / 61.27 | surface S5 in the patent |
| 7 | sphere | -44.27827 | 0.5 | air | surface S6 in the patent |
| 8 | sphere | 102.6493 | 9.4 | 1.58913 / 61.27 | surface S7 in the patent |
| 9 | sphere | -34.32682 | 2.5 | 1.78472 / 25.76 | surface S8 in the patent |
| 10 | sphere | -101.7558 | 0.5 | air | surface S9 in the patent |
| 11 | sphere | 45.26133 | 5.1 | 1.5168 / 64.17 | surface S10 in the patent |
| 12 | sphere | 142.304 | 17.704 | air | surface S11 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 0.7 | 1.5168 / 64.17 | polarizer plate, surface S13 in the patent |
| 15 | sphere | infinity | 0.125 | 1.58 / 58 | surface S14 in the patent |
| 16 | sphere | infinity | 0.7 | 1.5168 / 64.17 | surface S15 in the patent |
| 17 | sphere | infinity | 8.5298291 | air | surface S16 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0 | air | stop, surface S18 in the patent |
| 20 | sphere | 27.40444 | 4 | 1.66446 / 35.83 | surface S19 in the patent |
| 21 | sphere | infinity | 0.125 | 1.45 / 58 | surface S20 in the patent |
| 22 | sphere | infinity | 2.65 | 1.66446 / 35.83 | surface S21 in the patent |
| 23 | sphere | 51.24619 | 19.2 | air | surface S22 in the patent |
| 24 | even asphere | 30.24837 | 4.5 | 1.4918 / 57.4 | surface S23 in the patent |
| 25 | sphere | 33.3 | 10.5 | air | surface S24 in the patent |
| 26 | sphere | -14.45517 | 6.8 | 1.5168 / 64.17 | surface S25 in the patent |
| 27 | sphere | -35.82717 | 1.55 | air | surface S26 in the patent |
| 28 | even asphere | -26.2 | 4.3 | 1.4918 / 57.4 | surface S27 in the patent |
| 29 | sphere | -66 | 447 | air | surface S28 in the patent |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 0.4194 | -1.280000E-05 | -2.830000E-08 | 4.100000E-11 | -5.000000E-14 |
| 28 | -1.5309 | 4.670000E-06 | 1.770000E-08 | 4.570000E-12 | -2.920000E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 13 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 18 | 0 | 9.2836049 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.15 | printed | Table 1 |
| image_height | height of the chief ray in the image | object height 10.3 | 271 | mm | 3 | printed | Table 1, half of the image diagonal |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Rays traced through the table reach a height of 269.5 mm for an object height of 10.3 mm, on
  both sides of the axis, and are nearly parallel to the axis at the panel. Half of the printed
  image diagonal is 271 mm.
- The sharp picture lies at the printed distance of 447 mm. Very close to the axis the focus would
  lie farther away, at about 500 mm; the spherical aberration of the lens moves the best focus.
- The focal length calculated from the table is 18.1 mm at the d line, the printed one 18 mm.
- Indices are those of the named glasses at the d line: ZKN7, BK7, SF11, SK5, BASF2 and acrylic.
  The two cement layers have the printed indices of 1.58 and 1.45.
- The polarizer (four surfaces) is tilted by 45 degrees and the front group is shifted by 0.533
  mm, as printed. The film in the middle of the cement is not modeled.
- The patents US6239917B1 and US6280035B1 print the same table.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
