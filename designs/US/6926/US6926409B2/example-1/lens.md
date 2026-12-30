# Eyepiece mirror of a projector for two eyes, different curves in x and y

- lens: US6926409B2/example-1
- source: US6926409B2
- example: Example 1, in text.md
- type: projection mirror
- elements: 0
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A bent mirror, 163 mm x 122 mm, that is the screen of a projector for the eyes without glasses.
Two small projectors throw a picture for each eye on it. The mirror throws the light of each
projector to one eye only, by making a picture of the pupil of the projector there. The table runs
backwards, from the eye to the projector. By Olympus, from the patent "Projection viewing system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 852.87 from surface 1.
- Stop: surface 1, diameter 121.92.
- Fields, field angle in deg as (x, y): (30.3812, -9.9997).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | anamorphic asphere | y: -399.96, x: -502.13 | -255.86 | mirror | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.632 | 10.632 | 1.001500E-08 | 1.918800E-13 | 0 | 0 | 0.5357 | 0.6947 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 150 | -45.12 | -10 | -30 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the plane of the pupil of the projector, distance from its middle | (30.3812, -9.9997) | 0 | mm | 0.05 | printed | place of the image in the table |

## Printed but not compared

- Focal length: the patent prints none.

## Notes

- Object: the middle of the pupil of the eye, 1000 mm from the mirror at X -500, Y 150.38, Z
  -852.87. It is given here by the distance along z and the two angles. The patent turns this
  plane towards the mirror by the angles -10 and -30 degrees.
- Stop: the mirror itself, a rectangle of 162.56 mm x 121.92 mm. The diameter here is its height.
- Check: the light from the middle of the pupil meets the pupil of the projector in its middle.
  Over the whole mirror the spot is 13 mm wide (rms diameter), which is enough for a pupil.
- The two columns of numbers for the higher terms of the mirror stand under the wrong names: the
  patent prints R1 0.5357, R2 0.6947, P1 1.0015 x 10^-8 and P2 1.9188 x 10^-13. By size and by the
  formula of the patent the first two are P1 and P2 and the others R1 and R2.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
