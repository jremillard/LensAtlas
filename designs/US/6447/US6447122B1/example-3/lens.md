# US6447122B1, example 3: viewing prism with a reflective display

- lens: US6447122B1/example-3
- source: US6447122B1
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

A viewing prism for a head-mounted display. The light of the small display goes through a
condenser lens and the curved top of the prism, is totally reflected at an inclined face, comes
back from a concave free-form mirror and leaves the prism through an aspheric surface towards the
eye. It is traced from the eye to the display.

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
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, the pupil of the eye.
- Entrance pupil diameter: not given in the text. Use 3. No expected value depends on it.
- Field: not given in the text.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop, surface 1 in the patent |
| 2 | even asphere | 17.53188 | 9 | 1.4914 / 57.82 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | anamorphic asphere | y: -141.62325, x: -126.06681 | -5.6000031 | mirror | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 9.2759078 | mirror | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -40 | 0.4524453 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 30 | 2.4999953 | 1.4914 / 57.82 | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -30 | 0.2994811 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.491820E-05 | -1.049490E-06 | 3.626480E-08 | -5.634980E-10 | 2.956410E-12 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 50.7492 | -0.995099 | 2.373630E-05 | -1.604880E-07 | 6.482230E-09 | -5.587880E-11 | -0.154193 | -0.0883619 | 0.0615473 | 0.0989218 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -0.03948 | 13.1724 | 0 | 0 | decenter first |
| 5 | 0 | 0.0000009 | -38.1724 | 0 | 0 | decenter first |
| 7 | 0 | 13.6829807 | -49.4052 | 0 | 0 | decenter first |
| 9 | 0 | 0.000002 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -0.0000107 | 0 | 0 | 0 | decenter first |
| 13 | 0 | 0.1195305 | 3.0276 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y0 | image height in y | field (0, 0) | 0 | mm | 0.05 | printed | disposition data, center of the display |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The picture is sharpest for a virtual picture 1 m to 2 m away; for a very distant view the blur
  with a 3 mm pupil is about 0.05 mm on the axis and less towards the edge.
- The pupil, the field and the focal length are not printed.
- Only the way from the display to the eye is given here. The patent also lists the surfaces of
  the illumination, which uses the same prism.
- With this sign of the angles the middle ray meets the middle of the display within 0.01 mm. With
  the other sign there is no picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
