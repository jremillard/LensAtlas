# Relay lens for a head-worn display, magnification 1

- lens: US6130784A/example-2-relay
- source: US6130784A
- example: Numerical example 2, relay optical system, in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A relay lens for a display worn on the head. It makes a picture of a small display in the air, of
the same size, which an eyepiece then shows to the eye. A thick plastic lens stands in front of
the display, a mirror turns the light, and a glass lens follows. By Olympus, from the patent
"Resolution enhancing image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the axis and the angle of the mirror to it. After the mirror
  the signs of distances and radii turn around. The shifts, tilts and distances here were
  calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 2.12 from surface 1.
- Stop: not given in the text. Use surface 2. No expected value depends on it.
- Numerical aperture at the object 0.07.
- Fields, object height in mm as (x, y): (0, 0), (0, 3), (0, 6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 9.7 | 24.38 | 1.5254 / 56.2 | surface 1 in the patent |
| 2 | even asphere | -8.44 | 6 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -5.1265242 | mirror | mirror, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | 11.47 | 4.99 | 1.6914 / 49.6 | surface 4 in the patent |
| 7 | even asphere | -634.7 | 11.39 | air | surface 5 in the patent |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.8574 | -7.235400E-05 | -4.036600E-07 | 0 | 0 |
| 2 | -6.5437 | -2.406700E-04 | 1.567700E-06 | 0 | 0 |
| 6 | -2.9752 | -2.976900E-05 | 1.082800E-07 | -1.016700E-10 | -4.421500E-12 |
| 7 | 804.49 | -8.096800E-05 | -1.052900E-07 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -5.1265242 | 135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | size of the picture divided by the size of the display | near the axis | 1.0 |  | 0.02 | printed | text, description of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays from points of the display 0, 3 and 6 mm from the axis were traced within the
  printed numerical aperture of 0.07. They meet the picture 0, 2.97 and 6.01 mm from the axis,
  within 0.03 to 0.07 mm (rms diameter).
- Focal length: the patent prints none for this example.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
