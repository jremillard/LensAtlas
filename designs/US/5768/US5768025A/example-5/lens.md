# Eyepiece for a head-worn display with a freeform prism and a diffractive element, 36.201 mm

- lens: US5768025A/example-5
- source: US5768025A
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, diffractive, tilted
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 36.201
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus, from the patent "Optical system and image
display apparatus". A solid plastic prism with curved faces folds the light four times and also
works as the magnifier. None of its faces is round about an axis, so tilting them does no harm. A
glass plate with a diffractive surface is added to correct the colors. The table runs backwards,
from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle from the middle of the pupil.
  The angle turns counterclockwise, from z towards +y. The shifts, tilts and distances here were
  calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- The diffractive element is written as in the patent, by the ultra-high index method: a layer
  without thickness that has the index 1001 at the d line, and an Abbe number of -3.45. At another
  wavelength its index minus 1 grows in proportion to the wavelength.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1. It is the eye's side: the table runs from the eye to
  the display.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.25), (0, -11.25), (15, 0), (15, 11.25), (15, -11.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane, the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.36 | air | stop, pupil of the eye, patent surface 1 |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -292.331787, x: -64.4705 | 45.14677 | 1.5163 / 64.1 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -1501.496515, x: -102.59918 | -26.191259 | mirror | patent surface 3, inside the prism |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -292.331787, x: -64.4705 | -3.940205 | mirror | patent surface 4, inside the prism |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -119.796883, x: -49.36833 | -12.129715 | mirror | patent surface 5, inside the prism |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -292.331787, x: -64.4705 | -3.940205 | mirror | patent surface 6, inside the prism |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -119.796883, x: -49.36833 | -1.728726 | air | patent surface 7 |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1 | 1.5163 / 64.1 | patent surface 8, plate that carries the diffractive element |
| 16 | sphere | infinity | 0 | 1001 / -3.45 | patent surface 9, diffractive element |
| 17 | even asphere | -43047.588167 | 6.719524 | air | patent surface 10 |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | patent surface 11, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 4.362990E-09 | 0 | 0 | 0 |

| surface | Kx | Ky | AR | AP |
|---|---|---|---|---|
| 3 | 0 | 0 | 4.010200E-07 | -0.693944 |
| 5 | 0 | 0 | -8.704530E-08 | -0.04214 |
| 7 | 0 | 0 | 4.010200E-07 | -0.693944 |
| 9 | 0 | 0 | 9.461530E-07 | -0.548848 |
| 11 | 0 | 0 | 4.010200E-07 | -0.693944 |
| 13 | 0 | 0 | 9.461530E-07 | -0.548848 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 33.943 | -7.7 | 0 | 0 | decenter first |
| 4 | 0 | 54.712286 | 17.86 | 0 | 0 | decenter first |
| 6 | 0 | -65.921795 | -17.86 | 0 | 0 | decenter first |
| 8 | 0 | 30.042823 | -31.07 | 0 | 0 | decenter first |
| 10 | 0 | -27.766283 | 31.07 | 0 | 0 | decenter first |
| 12 | 0 | 30.042823 | -31.07 | 0 | 0 | decenter first |
| 14 | 0 | -27.547027 | 8.18 | 0 | 0 | decenter first |
| 18 | 0 | 3.885319 | 3.47 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | from the height at the display for small angles in y | 36.201 | mm | 2.80 | printed | table with the focal lengths |
| f_doe | focal length of the diffractive element | thin layer of index 1001 between its two surfaces, without the aspheric terms | 43.047 | mm | 0.01 | printed | table with the focal lengths |
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, y from its middle | (0, 0) | 0 | mm | 0.15 | printed | place of the display in the table |

## Printed but not compared

- The angles and ratios of the conditions (4) to (8), such as THETA_1 and THETA_2.

## Notes

- Check: rays from the 4 mm pupil were traced through all surfaces to the display. At the middle
  and the edges of the field they meet within 0.01 to 0.05 mm (rms diameter).
- Object: the text says "The object position is a virtual image position which is -1 m away from
  the pupil", and so does the sister patent US5790312A for its seven examples. The light that
  enters the pupil comes together 1 m behind it. With it the picture is sharper than with an
  object at infinity.
- Focal length: the traced value is 38.36 mm for y and 37.24 mm for x. The patent does not say how
  it defines the focal length of a folded system without symmetry, so the tolerance is wide.
- The prism face next to the eye is used twice, first to let the light in and then as a mirror by
  total reflection. It has a row for each pass.
- Fields: the patent prints the full angles 30 and 22.5 degrees.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
