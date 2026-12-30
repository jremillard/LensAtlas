# US6447122B1, example 1: viewing prism with a reflective display

- lens: US6447122B1/example-1
- source: US6447122B1
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

A viewing prism for a head-mounted display. Two plastic prism blocks are cemented at a half
mirror. The light of the small display goes through the curved top of the prism, is reflected by
the half mirror, comes back from a concave mirror at the end of the prism and leaves it through an
aspheric surface towards the eye. It is traced from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, the pupil of the eye.
- Entrance pupil diameter: not given in the text. Use 3. No expected value depends on it.
- Field: not given in the text.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | stop, surface 1 in the patent |
| 2 | even asphere | 80.87347 | 16 | 1.4914 / 57.82 | surface 2 in the patent |
| 3 | sphere | -41.74305 | -9 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 6.7175144 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -35 | 0.42814 | air | surface 5 in the patent |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 3.881620E-06 | 1.520300E-07 | -2.522510E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 6 | 0 | 6.7175144 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y0 | image height in y | field (0, 0) | 0 | mm | 0.05 | printed | disposition data, center of the display |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The picture is sharp for a very distant view: with a 3 mm pupil the blur is below 0.01 mm over
  24 x 18 degrees.
- The pupil, the field and the focal length are not printed.
- Only the way from the display to the eye is given here. The patent also lists the surfaces of
  the illumination, which uses the same prism.
- With this sign of the angles the middle ray meets the middle of the display within 0.01 mm. With
  the other sign there is no picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
