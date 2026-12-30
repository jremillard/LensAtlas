# Eyepiece for a head-worn display with a freeform prism and a diffractive element, 38.531 mm

- lens: US5768025A/example-7
- source: US5768025A
- example: Example 7, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, diffractive, tilted
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 38.531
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
| 1 | sphere | infinity | 31 | air | stop, pupil of the eye, patent surface 1 |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 12.712504 | 1.4922 / 57.5 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -141.407945, x: -126.83786 | -14.018005 | mirror | patent surface 3, inside the prism |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 13.330248 | mirror | patent surface 4, inside the prism |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -41.519166 | 11.658862 | air | patent surface 5 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1 | 1.5163 / 64.1 | patent surface 6, plate that carries the diffractive element |
| 12 | sphere | infinity | 0 | 1001 / -3.45 | patent surface 7, diffractive element |
| 13 | even asphere | 91082.138394 | 4.585592 | air | patent surface 8 |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | patent surface 9, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.016240E-07 | 1.775720E-09 | -7.227000E-12 | 1.082090E-14 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 5.142410E-07 | 6.914830E-11 | 2.374720E-13 | -9.788140E-17 | -0.079009 | 0.169964 | -0.300765 | -0.242091 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -1.79 | 0 | 0 | decenter first |
| 4 | 0 | -5.912977 | 23.89 | 0 | 0 | decenter first |
| 6 | 0 | 0.258045 | -23.89 | 0 | 0 | decenter first |
| 8 | 0 | 23.297981 | -42.53 | 0 | 0 | decenter first |
| 10 | 0 | 1.015251 | 15.33 | 0 | 0 | decenter first |
| 14 | 0 | 17.129107 | 4.12 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | from the height at the display for small angles in y | 38.531 | mm | 2.34 | printed | table with the focal lengths |
| f_doe | focal length of the diffractive element | thin layer of index 1001 between its two surfaces, without the aspheric terms | -91.082 | mm | 0.01 | printed | table with the focal lengths |

## Printed but not compared

- The angles and ratios of the conditions (4) to (8), such as THETA_1 and THETA_2.

## Notes

- Check: rays from the 4 mm pupil were traced through all surfaces to the display. At the middle
  and the edges of the field they meet within 0.02 to 0.15 mm (rms diameter).
- Object: the text says "The object position is a virtual image position which is -1 m away from
  the pupil", and so does the sister patent US5790312A for its seven examples. The light that
  enters the pupil comes together 1 m behind it. With it the picture is sharper than with an
  object at infinity.
- Focal length: the traced value is 40.33 mm for y and 38.50 mm for x. The patent does not say how
  it defines the focal length of a folded system without symmetry, so the tolerance is wide.
- The place of the display is as printed. The middle of the picture falls 16.4 mm away from the
  printed middle, but in the printed plane and sharp there. So only the point from which the
  patent measures the display is unusual or a misprint.
- The prism face next to the eye is used twice, first to let the light in and then as a mirror by
  total reflection. It has a row for each pass.
- Fields: the patent prints the full angles 40 and 30 degrees.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
