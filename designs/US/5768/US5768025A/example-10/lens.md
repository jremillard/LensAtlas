# Eyepiece for a head-worn display with a freeform prism and a gradient index plate

- lens: US5768025A/example-10
- source: US5768025A
- example: Example 10, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, gradient index, tilted
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 27.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus, from the patent "Optical system and image
display apparatus". A solid plastic prism with curved faces folds the light twice and also works
as the magnifier. None of its faces is round about an axis, so tilting them does no harm. A part
whose index falls with the distance from its axis is added to correct the colors. The table runs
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
- The patent gives the place of each surface as Y, Z and an angle from the middle of the pupil.
  The angle turns counterclockwise, from z towards +y. The shifts, tilts and distances here were
  calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Gradient index: n(r) = N0 + N1 r², with r the distance from the axis of the part.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1. It is the eye's side: the table runs from the eye to
  the display.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.2), (0, -17.2), (22.7, 0), (22.7, 17.2), (22.7, -17.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane, the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.921 | air | stop, pupil of the eye, patent surface 1 |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -209.268, x: -95.115 | 4.441862 | 1.49216 / 57.5 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -67.801, x: -58.22 | -22.014451 | mirror | patent surface 3, inside the prism |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -209.268, x: -95.115 | 1.385731 | mirror | patent surface 4, inside the prism |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 0.258214 | air | patent surface 5 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 5 | gradient | patent surface 6, gradient index part |
| 12 | sphere | infinity | 3.758633 | air | patent surface 7 |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | patent surface 8, image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.58756 | 1.49216 | -1.0050E-04 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 7.838680E-07 | 2.994720E-13 | 1.529740E-14 | -5.028920E-17 | -0.449899 | -7.94713 | 0.654541 | -0.13873 |
| 5 | 0 | 0 | 4.270470E-07 | -7.702850E-11 | 4.079320E-22 | 1.059090E-17 | 0.107024 | 0.496744 | 119.38 | -0.00923056 |
| 7 | 0 | 0 | 7.838680E-07 | 2.994720E-13 | 1.529740E-14 | -5.028920E-17 | -0.449899 | -7.94713 | 0.654541 | -0.13873 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 18.335 | -12 | 0 | 0 | decenter first |
| 4 | 0 | -29.25378 | 39.44 | 0 | 0 | decenter first |
| 6 | 0 | 19.770629 | -39.44 | 0 | 0 | decenter first |
| 8 | 0 | 6.519354 | -50.56 | 0 | 0 | decenter first |
| 10 | 0 | -8.092461 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -0.545188 | 15.67 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, y from its middle | (0, 0) | 0 | mm | 0.15 | printed | place of the display in the table |

## Printed but not compared

- Sectional views of the light paths: only as figures.

## Notes

- Check: rays from the 4 mm pupil were traced through all surfaces to the display. At the middle
  and the edges of the field they meet within 0.02 to 0.07 mm (rms diameter).
- Object: the text says "The object position is a virtual image position which is -1 m away from
  the pupil", and so does the sister patent US5790312A for its seven examples. The light that
  enters the pupil comes together 1 m behind it. With it the picture is sharper than with an
  object at infinity.
- Surface 4 of the patent: CR is printed as 0.1529474 x 10^-13. It is the same face as surface 2,
  which has 0.152974 x 10^-13, so that value is used.
- The prism is the same in the examples 8 to 13. Only the added part and the place of the display
  change.
- N1 is also printed for other colors: -0.1068 x 10^-3 at the F line and -0.9399 x 10^-4 at the C
  line. N0 is printed only at the d line, with the Abbe number 57.5.
- The prism face next to the eye is used twice, first to let the light in and then as a mirror by
  total reflection. It has a row for each pass.
- Fields: the patent prints the full angles 45.4 and 34.4 degrees.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
