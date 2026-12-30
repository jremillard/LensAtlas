# Projector lens with a shifted condenser lens for a liquid crystal display

- lens: US6193376B1/table-4
- source: US6193376B1
- example: Table 4, sixth embodiment, in text.md
- type: projection
- elements: 6
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens by Minolta for a projector with a reflecting liquid crystal display. The lamp
has to light the display at a slant, so the condenser lens right in front of the display is
shifted sideways by more than half the height of the picture. The display is turned a little to
keep the picture sharp. One more lens is shifted and turned by a small amount for a better
picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the shift and the tilt of single parts from the axis of the projection lens.
  The shifts and tilts here are these numbers; their directions are not told in the text and were
  chosen by the sharpness of the picture.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): a point of the screen, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 8, diameter 6.
- Aperture: 6 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 345), (0, -345), (480, 0), (480, 345), (480,
  -345).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | plane parallel to the screen, at the first lens; not in the patent |
| 2 | sphere | 80.09806 | 1.1 | 1.5168 / 64.12 | surface r1 in the patent |
| 3 | sphere | 30.57972 | 8.582449 | air | surface r2 in the patent |
| 4 | sphere | 33.89259 | 1.1 | 1.4927 / 57.49 | surface r3 in the patent |
| 5 | even asphere | 18.95435 | 91.656808 | air | surface r4 in the patent |
| 6 | sphere | 53.13865 | 6.608267 | 1.65224 / 44.92 | surface r5 in the patent |
| 7 | sphere | 177.18527 | 46.022078 | air | surface r6 in the patent |
| 8 | sphere | infinity | 8.151983 | air | stop, surface diaphragm in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 58.32102 | 5.807892 | 1.5168 / 64.12 | surface r8 in the patent |
| 11 | sphere | -28.73219 | 1.1028782 | 1.7552 / 27.58 | surface r9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -74.45537 | 69.61991 | air | surface r10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 109.55466 | 8.978866 | 1.5168 / 64.12 | surface r11 in the patent |
| 16 | sphere | -164.68135 | 2.271868 | air | surface r12 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.983596 | 6.471620E-06 | -2.936210E-09 | 1.413080E-11 | -1.676440E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 9 | 0 | 0.301943 | 0.623887 | 0 | 0 | decenter first |
| 12 | 0 | -0.2267074 | -0.623887 | 0 | 0 | decenter first |
| 14 | 0 | 16.324282 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -16.324282 | 5.467717 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| spot | sharpness of the picture (rms diameter of the spot) | points of the field, stop of 6 mm | 0 | mm | 0.04 | printed | Table 4: the image plane stands at 80.870644 mm behind r10 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The sign of the last aspheric term (r¹⁰) is missing in the text: printed +0.167644E-13, used
  -0.167644E-13. With the printed sign the picture is blurred by 0.3 mm and more at the sides;
  with the minus sign it is sharp everywhere. The other tables of this patent lost minus signs
  too.
- The table prints no distances around r11. They follow from the printed places: r11 stands
  84.679785 mm behind the diaphragm and the display 80.870644 mm behind r10.
- The diameter of the stop is not printed. 6 mm is a choice for the test.
- Check: light from each of the listed points that fills the stop meets on the image within 0.006
  to 0.019 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
