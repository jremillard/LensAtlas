# Eyepiece for a head-worn display with a freeform prism and a diffractive element, 28.775 mm

- lens: US5768025A/example-4
- source: US5768025A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, diffractive, tilted
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 28.775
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
| 1 | sphere | infinity | 25.411 | air | stop, pupil of the eye, patent surface 1 |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -63.687638, x: -52.93087 | 8.471688 | 1.4922 / 57.5 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -74.468047, x: -56.85709 | -27.265367 | mirror | patent surface 3, inside the prism |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -63.687638, x: -52.93087 | -2.700008 | mirror | patent surface 4, inside the prism |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -32.35945, x: -28.57891 | -1.563079 | air | patent surface 5 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.25 | 1.5163 / 64.1 | patent surface 6, plate that carries the diffractive element |
| 12 | sphere | infinity | 0 | 1001 / -3.45 | patent surface 7, diffractive element |
| 13 | even asphere | -464779 | 5.186958 | air | patent surface 8 |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | patent surface 9, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -7.964880E-09 | 2.333110E-11 | 0 | 0 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 2.377560E-06 | 4.978210E-16 | -2.798700E-14 | -8.801620E-17 | -0.194847 | 54.229862 | -0.082177 | -0.563852 |
| 5 | 0 | 0 | -1.751620E-13 | 1.014020E-11 | -1.332710E-13 | -3.132640E-16 | -102.638843 | 2.769603 | 0.488057 | -0.048522 |
| 7 | 0 | 0 | 2.377560E-06 | 4.978210E-16 | -2.798700E-14 | -8.801620E-17 | -0.194847 | 54.229862 | -0.082177 | -0.563852 |
| 9 | 0 | 0 | 1.807170E-05 | -2.152210E-08 | 1.074740E-10 | -1.172150E-13 | -1.13248 | -0.971905 | 6.880000E-04 | 0.051621 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 42.65 | -21.79 | 0 | 0 | decenter first |
| 4 | 0 | -35.841599 | 34.46 | 0 | 0 | decenter first |
| 6 | 0 | 24.758625 | -34.46 | 0 | 0 | decenter first |
| 8 | 0 | -13.997881 | -50.18 | 0 | 0 | decenter first |
| 10 | 0 | -13.323029 | 24.18 | 0 | 0 | decenter first |
| 14 | 0 | 0.129365 | 10.43 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | from the height at the display for small angles in y | 28.775 | mm | 1.17 | printed | table with the focal lengths |
| f_doe | focal length of the diffractive element | thin layer of index 1001 between its two surfaces, without the aspheric terms | 464.779 | mm | 0.014 | printed | table with the focal lengths |
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, y from its middle | (0, 0) | 0 | mm | 0.15 | printed | place of the display in the table |

## Printed but not compared

- The angles and ratios of the conditions (4) to (8), such as THETA_1 and THETA_2.

## Notes

- Check: rays from the 4 mm pupil were traced through all surfaces to the display. At the middle
  and the edges of the field they meet within 0.01 to 0.04 mm (rms diameter).
- Object: the text says "The object position is a virtual image position which is -1 m away from
  the pupil", and so does the sister patent US5790312A for its seven examples. The light that
  enters the pupil comes together 1 m behind it. With it the picture is sharper than with an
  object at infinity.
- Focal length: the traced value is 29.68 mm for y and 28.26 mm for x. The patent does not say how
  it defines the focal length of a folded system without symmetry, so the tolerance is wide.
- Surface 5 of the patent: it prints CR as -0.107474 x 10^-9. With it a large part of the light is
  lost. With +0.107474 x 10^-9 the picture is sharp over the whole field and its middle falls on
  the middle of the display within 0.002 mm, so the sign is a misprint.
- The prism face next to the eye is used twice, first to let the light in and then as a mirror by
  total reflection. It has a row for each pass.
- Fields: the patent prints the full angles 40 and 30 degrees.
- US5995291A, a second patent with the same tables, prints CR as +0.107474 x 10^-9.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
