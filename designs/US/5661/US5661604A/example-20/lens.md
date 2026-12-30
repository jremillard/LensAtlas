# Eyepiece of a helmet display with a diffractive element, example 20, 32.8 mm

- lens: US5661604A/example-20
- source: US5661604A
- example: Example 20
- type: head-mounted display
- elements: 2
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 26.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head by Olympus, from the patent "Image display apparatus".
The eye looks through a glass block with a half-transparent mirror at 45 degrees. The light of the
eye passes through the half mirror to a concave mirror, comes back and is thrown sideways onto the
display. A diffractive element takes away the color fringes that the lens makes. The table runs
backwards, from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives an ordinary table with distances. The half mirror was put at 45 degrees here,
  as the text says, and the axes turn with it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.5), (0, -16.5), (22, 0), (22, 16.5), (22,
  -16.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, pupil of the eye, surface 0 in the patent |
| 2 | sphere | 78.81862 | 33 | 1.5254 / 56.25 | surface 1 in the patent |
| 3 | sphere | -73.11829 | 0 | 1001 / -3.45 | diffractive element, surface 2 in the patent |
| 4 | even asphere | -73.11389 | 0.5 | air | surface 3 in the patent |
| 5 | sphere | -292.23283 | 3 | 1.5254 / 56.25 | surface 4 in the patent |
| 6 | sphere | -182.26137 | -3 | mirror | concave mirror, surface 5 in the patent |
| 7 | sphere | -292.23283 | -0.5 | air | surface 6 in the patent |
| 8 | even asphere | -73.11389 | 0 | 1001 / -3.45 | diffractive element, surface 7 in the patent |
| 9 | sphere | -73.11829 | -16.5 | 1.5254 / 56.25 | surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 9.8994949 | mirror | half-transparent mirror at 45 degrees, surface 9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | even asphere | infinity | 4 | air | surface 10 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 5.562920E-10 | -1.613400E-12 | 1.780460E-15 |
| 8 | 0 | 5.562920E-10 | -1.613400E-12 | 1.780460E-15 |
| 13 | -1 | 1.773300E-06 | 8.960540E-08 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 10 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 12 | 0 | -9.8994949 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface | the paraxial picture of a point 1 m in front of the eye | 4 | mm | 0.4 | printed | table of example 20 in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints no focal length; the table gives 32.76 mm. The proof of the table is the place
  of the display: it stands where the eye sees its picture about 1 m away (-1 dioptre), in all 20
  examples.
- The light passes the half mirror twice. Only the reflection has a row.
- The field of view is printed 44 x 33 degrees and the pupil 8 mm.
- The spots on the display (RMS diameter, pupil 8 mm) are 0.01 to 0.03 mm.
- The diffractive element is written as in the patent, by the ultra-high index method: a layer
  without thickness with the index 1001 at the d line and an Abbe number of -3.45. At another
  wavelength its index minus 1 grows in proportion to the wavelength.
- The thickness of the layer behind surface 7 is printed -0.500600. Layers of this kind have no
  thickness, and the same layer has 0.000000 at its first passage (surface 2). With 0 the picture
  is sharp, with the printed number there is none. So 0 is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
