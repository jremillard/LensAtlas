# Eyepiece for a head-worn display with a freeform prism and a diffractive element, 27.715 mm

- lens: US5768025A/example-2
- source: US5768025A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, diffractive, tilted
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 27.715
- half_field_deg: 24.3
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus, from the patent "Optical system and image
display apparatus". A solid plastic prism with curved faces folds the light twice and also works
as the magnifier. None of its faces is round about an axis, so tilting them does no harm. A glass
plate with a diffractive surface is added to correct the colors. The table runs backwards, from
the eye to the display.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 15), (0, -15), (20, 0), (20, 15), (20, -15).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane, the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.485 | air | stop, pupil of the eye, patent surface 1 |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -79.38031, x: -80.18493 | 8.971629 | 1.4922 / 57.5 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -80.7089, x: -61.92076 | -27.807548 | mirror | patent surface 3, inside the prism |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -79.38031, x: -80.18493 | -7.139325 | mirror | patent surface 4, inside the prism |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -42.27641, x: -89.13397 | 1.029194 | air | patent surface 5 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.25 | 1.5163 / 64.1 | patent surface 6, plate that carries the diffractive element |
| 12 | sphere | infinity | 0 | 1001 / -3.45 | patent surface 7, diffractive element |
| 13 | even asphere | -259967.754835 | 4.663314 | air | patent surface 8 |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | patent surface 9, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 2.955130E-08 | -2.701620E-11 | 2.238600E-13 | -3.287510E-16 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.469560E-06 | 5.495790E-16 | -2.584660E-14 | -7.322600E-16 | -0.147439 | 55.826649 | 0.0125 | -0.775575 |
| 5 | 0 | 0 | 3.799500E-12 | 5.871130E-11 | -5.775260E-14 | -1.079060E-15 | -151.584065 | 1.826841 | 0.952204 | -0.242091 |
| 7 | 0 | 0 | 1.469560E-06 | 5.495790E-16 | -2.584660E-14 | -7.322600E-16 | -0.147439 | 55.826649 | 0.0125 | -0.775575 |
| 9 | 0 | 0 | 3.627490E-08 | -1.234330E-08 | 0 | 0 | -14.544698 | 0.08867 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 41.448 | -21.53 | 0 | 0 | decenter first |
| 4 | 0 | -36.737847 | 33.61 | 0 | 0 | decenter first |
| 6 | 0 | 25.630056 | -33.61 | 0 | 0 | decenter first |
| 8 | 0 | -12.30879 | -64.81 | 0 | 0 | decenter first |
| 10 | 0 | -13.849548 | 42.3 | 0 | 0 | decenter first |
| 14 | 0 | -5.549858 | 5.06 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | from the height at the display for small angles in y | 27.715 | mm | 1.11 | printed | table with the focal lengths |
| f_doe | focal length of the diffractive element | thin layer of index 1001 between its two surfaces, without the aspheric terms | 259.967 | mm | 0.01 | printed | table with the focal lengths |
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, y from its middle | (0, 0) | 0 | mm | 0.15 | printed | place of the display in the table |

## Printed but not compared

- The angles and ratios of the conditions (4) to (8), such as THETA_1 and THETA_2.

## Notes

- Check: rays from the 4 mm pupil were traced through all surfaces to the display. At the middle
  and the edges of the field they meet within 0.01 to 0.03 mm (rms diameter).
- Object: the text says "The object position is a virtual image position which is -1 m away from
  the pupil", and so does the sister patent US5790312A for its seven examples. The light that
  enters the pupil comes together 1 m behind it. With it the picture is sharper than with an
  object at infinity.
- Focal length: the traced value is 27.85 mm for y and 28.09 mm for x. The patent does not say how
  it defines the focal length of a folded system without symmetry, so the tolerance is wide.
- The prism face next to the eye is used twice, first to let the light in and then as a mirror by
  total reflection. It has a row for each pass.
- Fields: the patent prints the full angles 40 and 30 degrees.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- Two misprints: the patent has AR of its surface 3 as -0.37995 x 10^-11 and the angle of its
  surface 5 as 84.34 degrees. The sister patent US5790312A prints +0.37995 x 10^-11 and 86.34
  degrees. With these two values the light is sharper and the middle of the picture falls on the
  middle of the display (0.002 mm instead of 0.1 mm), so they are used here.
