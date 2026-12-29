# Eyepiece for a head-worn display with a prism and three inner reflections

- lens: US5699194A/example-5
- source: US5699194A
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 17.3
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus, from the patent "Image display apparatus
comprising an internally reflecting ocular optical system". A single solid glass prism with three
faces does all the work. The light is reflected three times inside, once at the coated front face
and twice at the back face. The front face is curved differently in the two directions, the back
is flat and the exit is a sphere. The table runs backwards, from the eye to the display.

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
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity. It is the eye's side: the table runs from the eye to the display.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.6), (0, -10.6), (14, 0), (14, 10.6), (14, -10.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane, the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30 | air | stop, pupil of the eye, patent surface 1 |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 155.857, x: 108.364 | 20.144659 | 1.5163 / 64.15 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -21.086273 | mirror | patent surface 3, inside the prism |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: 155.857, x: 108.364 | 20.144659 | mirror | patent surface 4, inside the prism, reflecting coating |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -24.099038 | mirror | patent surface 5, inside the prism |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 70.244 | -1.189045 | air | patent surface 6 |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | patent surface 7, image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | AP | BP |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -1.150800E-07 | 1.146800E-10 | -1.333 | -1.7019 |
| 7 | 0 | 0 | -1.150800E-07 | 1.146800E-10 | -1.333 | -1.7019 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -20 | -30.81 | 0 | 0 | decenter first |
| 4 | 0 | 9.450844 | -6.51 | 0 | 0 | decenter first |
| 6 | 0 | -7.105972 | 6.51 | 0 | 0 | decenter first |
| 8 | 0 | 9.450844 | -6.51 | 0 | 0 | decenter first |
| 10 | 0 | -21.474148 | -25.34 | 0 | 0 | decenter first |
| 12 | 0 | -22.731245 | 2.57 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| theta_1 | angle between the ray straight ahead and the normal of the first face | (0, 0) | 21.92 | deg | 1 | printed | values for the conditions, Example 5 |
| theta_2 | the same at the second face, first time | (0, 0) | 29.66 | deg | 0.5 | printed | values for the conditions, Example 5 |
| theta_3 | the same inside the first face | (0, 0) | 37.39 | deg | 1.7 | printed | values for the conditions, Example 5 |
| theta_4 | the same at the second face, second time | (0, 0) | 45.13 | deg | 3 | printed | values for the conditions, Example 5 |

## Printed but not compared

- theta_5 -2.36 and theta_i 23.58 degrees at the last face and the display: the trace gives 1.2
  and 20.7 degrees. See the notes.

## Notes

- Check: rays from the 4 mm pupil were traced through all surfaces to the display. At the middle
  and the edges of the field they meet within 0.02 to 0.07 mm (rms diameter).
- The table and the printed angles do not belong exactly together. The traced angles are 22.7,
  29.4, 36.1 and 42.9 degrees, and the middle of the picture falls 1.7 mm from the middle of the
  display. But the picture is sharp over the whole field at the printed place, so the table is
  that of a working design, perhaps of a slightly older or newer one than the angles.
- The angle of the display is printed as "0 60.09" in the table, without its sign theta. It is
  60.09 degrees.
- The other nine examples of the patent are left out: with their tables the light does not form a
  sharp picture. The page images of the first three show the same numbers as the text.
- Two faces are used twice: the light meets each of them again as a mirror. They have a row for
  each pass.
- Focal length: not printed. The trace gives 39.6 mm for x and 39.4 mm for y.
- Fields: the patent prints the full angles 28 and 21.2 degrees.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
