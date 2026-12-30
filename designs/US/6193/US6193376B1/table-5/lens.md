# Projector lens with a shifted condenser lens for a mirror display

- lens: US6193376B1/table-5
- source: US6193376B1
- example: Table 5, seventh embodiment, in text.md
- type: projection
- elements: 6
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens by Minolta for a projector with a mirror display (DMD). The lamp has to light
the display at a slant, so the condenser lens right in front of the display is shifted sideways by
more than half the height of the picture. The display is turned a little to keep the picture
sharp.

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
- Fields, object height in mm as (x, y): (0, 0), (0, 300), (0, -300), (480, 0), (480, 300), (480,
  -300).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | plane parallel to the screen, at the first lens; not in the patent |
| 2 | sphere | 42.2597 | 4.54 | 1.5168 / 64.12 | surface r1 in the patent |
| 3 | sphere | 24.4074 | 5.62 | air | surface r2 in the patent |
| 4 | sphere | 29.5219 | 4.02 | 1.4927 / 57.49 | surface r3 in the patent |
| 5 | even asphere | 13.8174 | 34.95 | air | surface r4 in the patent |
| 6 | sphere | 31.4622 | 9.47 | 1.65224 / 44.92 | surface r5 in the patent |
| 7 | sphere | 166.3567 | 24.31 | air | surface r6 in the patent |
| 8 | sphere | infinity | 1.18 | air | stop, surface diaphragm in the patent |
| 9 | sphere | 79.062 | 5.26 | 1.5168 / 64.12 | surface r7 in the patent |
| 10 | sphere | -13.6775 | 4.35 | 1.7552 / 27.58 | surface r8 in the patent |
| 11 | sphere | -27.2685 | 40 | air | surface r9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 125 | 12 | 1.5168 / 64.12 | surface r10 in the patent |
| 14 | sphere | -200 | 0.29 | air | surface r11 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.7756 | 2.405430E-05 | -1.117260E-07 | 4.582450E-10 | -6.782520E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 12 | 0 | 16 | 0 | 0 | 0 | decenter first |
| 15 | 0 | -16 | 3.2 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| spot | sharpness of the picture (rms diameter of the spot) | points of the field, stop of 6 mm | 0 | mm | 0.05 | printed | Table 5: the image plane stands at 0.29 mm behind r11 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The sign of the last aspheric term (r¹⁰) is missing in the text: printed +6.78252E-13, used
  -6.78252E-13. With the printed sign the picture is blurred by 0.7 mm and more at the sides; with
  the minus sign it is sharp everywhere. The other tables of this patent lost minus signs too.
- The diameter of the stop is not printed. 6 mm is a choice for the test.
- Check: light from each of the listed points that fills the stop meets on the image within 0.009
  to 0.031 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
