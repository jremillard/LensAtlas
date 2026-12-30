# Laser scanner with two curved mirrors instead of a scanning lens, 240 mm

- lens: US5777774A/embodiment-2
- source: US5777774A
- example: Embodiment 2, TABLES 2 and 3
- type: laser scanning mirrors
- elements: 3
- surfaces: sphere, toroid, even asphere, mirror, tilted and decentered
- materials: refractive index
- configurations: 3
- object: infinity
- focal_length_mm: 240
- half_field_deg: not given
- wavelength_um: 0.78
- reading: AI

## Description

Optics of a laser printer by Asahi Kogaku (Pentax). Two curved mirrors take the place of the usual
f-theta lens: the first spreads the scan along the line, the second gathers the light. A long toric
lens near the drum, almost without power along the line, images the polygon facet onto the drum
across the line, so that small tilts of the facets do no harm. A lens and a cylinder lens for the
laser beam stand in front of the polygon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface. The axes do not
  turn around at a mirror, so after a mirror the light can run against z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- y runs along the scan line, x across it. The scan comes from the turning of the polygon by the
  angle `scan`; `back` takes the turn away again for the axes behind it.
- Toroid: a circle or, on the first curved mirror, an asphere along the scan line, and across it a
  circle with the radius x in the plane of the normal.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis (r = y on the first curved mirror). K is the usual conic constant (0 is a
  sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: not given. Use 6. No expected value depends on it.
- Field: not given.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 12, plane.

| position | scan | back |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 6 | -6 |
| 3 | 12 | -12 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 131.8 | 4 | 1.51072 | surface 1 in the patent |
| 2 | sphere | infinity | 14.5 | air | surface 2 in the patent |
| 3 | toroid | y: infinity, x: 35.75 | 4 | 1.51072 | surface 3 in the patent |
| 4 | sphere | infinity | 90.5 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  | turn of the polygon |
| 6 | sphere | infinity | 0 | mirror | surface 5 in the patent, polygon |
| 7 | coordinate break |  | -40 |  |  |
| 8 | toroid | y: -227.605, x: infinity | 55 | mirror | surface 6 in the patent, first curved mirror |
| 9 | even asphere | -370.401 | -70 | mirror | surface 7 in the patent, second curved mirror |
| 10 | toroid | y: 500.256, x: -45.93 | -5 | 1.48617 | surface 8 in the patent, toric lens |
| 11 | sphere | 513.192 | -96.769 | air | surface 9 in the patent |
| 12 | sphere | infinity |  |  | image, the photoconductive drum |

Materials are refractive indices.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 7.572 | -1.2406E-07 | 2.49863E-10 | -1.55223E-13 |
| 9 | 0 | -2.5436E-08 | 2.94927E-12 | -2.23829E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | scan | 0 | 0 | decenter first |
| 7 | 0 | 0 | back | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) behind the polygon: change of the place y in the image plane per change of the angle of the light, near the middle | position 1 | 240 | mm | 1.0 | printed | Table 2, text.md: f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The folds are left out. In the patent each mirror sends the light a little upwards: the separation
  angles are 7 degrees at the polygon, 4.36 at the first and 4.64 at the second curved mirror, and
  the toric lens is shifted by e = -7.19 mm. The text does not say clearly enough on which side each
  angle counts. Here all of them are 0, so the light goes back through itself; for the scan along
  the line this makes hardly a difference.
- The patent prints the radii as seen in the direction of the light. Behind the polygon and behind
  the second curved mirror the light runs against z here, so there the signs are reversed, also
  those of the aspheric terms of the first curved mirror.
- Ray trace: turning the polygon by 0, 6 and 12 degrees moves the light to 0.00, 50.28 and 100.75 mm
  from the middle; 240 mm times twice the angle is 0, 50.27 and 100.53 mm. In the middle a beam of 6
  mm is sharp within 0 um (RMS along the line).
- The table was read by an AI from the text of the patent and traced before it was taken.
