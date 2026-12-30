# Eyepiece for a head-worn display with a freeform prism and a diffractive element, 27.778 mm

- lens: US5768025A/example-6
- source: US5768025A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, diffractive, tilted
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 27.778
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
| 1 | sphere | infinity | 30.968 | air | stop, pupil of the eye, patent surface 1 |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 0.3 | 1.5163 / 64.1 | patent surface 2, plate that carries the diffractive element |
| 4 | sphere | infinity | 0 | 1001 / -3.45 | patent surface 3, diffractive element |
| 5 | even asphere | -1014751.75463 | -5.56427 | air | patent surface 4 |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -73.944129, x: -69.91809 | 10.688477 | 1.4922 / 57.5 | patent surface 5 |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -80.26792, x: -62.52811 | -27.865896 | mirror | patent surface 6, inside the prism |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -73.944129, x: -69.91809 | -9.711886 | mirror | patent surface 7, inside the prism |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -53.640971, x: -36.56938 | 1.683469 | air | patent surface 8 |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | patent surface 9, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 7.872680E-10 | 1.829290E-12 | -1.311260E-14 | 1.306090E-17 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 1.730920E-06 | 3.947780E-16 | -3.103300E-14 | -4.212750E-17 | -0.180837 | 56.720372 | -0.033823 | -0.622396 |
| 9 | 0 | 0 | -4.061130E-13 | 1.370270E-11 | -4.787110E-14 | -1.071780E-16 | -640.994824 | 2.330409 | 0.475262 | 0.169588 |
| 11 | 0 | 0 | 1.730920E-06 | 3.947780E-16 | -3.103300E-14 | -4.212750E-17 | -0.180837 | 56.720372 | -0.033823 | -0.622396 |
| 13 | 0 | 0 | 3.130930E-05 | -9.818650E-08 | 1.535770E-10 | -7.109290E-14 | -0.887541 | -0.531847 | -0.347911 | -0.245694 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.528 | -3.52 | 0 | 0 | decenter first |
| 6 | 0 | 45.90882 | -21.19 | 0 | 0 | decenter first |
| 8 | 0 | -35.790176 | 31.62 | 0 | 0 | decenter first |
| 10 | 0 | 24.873121 | -31.62 | 0 | 0 | decenter first |
| 12 | 0 | -14.684792 | -58.56 | 0 | 0 | decenter first |
| 14 | 0 | -23.132107 | 40.04 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | from the height at the display for small angles in y | 27.778 | mm | 1.11 | printed | table with the focal lengths |
| f_doe | focal length of the diffractive element | thin layer of index 1001 between its two surfaces, without the aspheric terms | 1014.751 | mm | 0.03 | printed | table with the focal lengths |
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
- Focal length: the traced value is 28.28 mm for y and 28.13 mm for x. The patent does not say how
  it defines the focal length of a folded system without symmetry, so the tolerance is wide.
- Surface 4 of the patent: it prints A and B with x 10^9 and x 10^11. The minus signs of the
  powers are missing, so 10^-9 and 10^-11 are used.
- The prism face next to the eye is used twice, first to let the light in and then as a mirror by
  total reflection. It has a row for each pass.
- Fields: the patent prints the full angles 40 and 30 degrees.
- US5995291A, a second patent with the same tables, prints 10^-9 and 10^-11 for A and B of surface
  4.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
