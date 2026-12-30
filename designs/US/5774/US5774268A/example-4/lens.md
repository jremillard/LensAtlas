# Eyepiece for a head-worn display with a prism and two reflections, 32.27 mm

- lens: US5774268A/example-4
- source: US5774268A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 32.27
- half_field_deg: 32.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism in front of the eye. The light is
reflected twice inside it. The table runs backwards, from the eye to the display. By Olympus, from
the patent "Head- or face-mounted image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and the angle theta, from the middle of the
  pupil, or as distances along the axis. The shifts, tilts and distances here were calculated from
  these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.26), (0, -17.26), (28.91, 0), (28.91,
  17.26), (28.91, -17.26).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.451 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -427.463, x: -57.226 | -16.2632034 | 1.49216 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -75.807, x: -48.7 | -52.2031798 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -427.463, x: -57.226 | -0.9073173 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 5.4215474 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.24575 | 20 | 4.032040E-07 | -5.268170E-11 | 0 | 0 | -0.23505 | -0.234999 | 0 | 0 |
| 5 | -1.16876 | -1.58925 | -2.497000E-09 | -1.332290E-10 | 0 | 0 | 3.70827 | -0.207493 | 0 | 0 |
| 7 | -3.24575 | 20 | 4.032040E-07 | -5.268170E-11 | 0 | 0 | -0.23505 | -0.234999 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -41.788 | 7 | 0 | 0 | decenter first |
| 4 | 0 | 72.6021797 | -57.185 | 0 | 0 | decenter first |
| 6 | 0 | -53.0131711 | 57.185 | 0 | 0 | decenter first |
| 8 | 0 | 7.3895061 | 42.016 | 0 | 0 | decenter first |
| 10 | 0 | 12.9598377 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The eccentricity Z counts from the first face of the prism for the faces and from the pupil for
  the display. With this the ray straight ahead meets the middle of the display within 0.006 mm;
  the patent does not say it.
- K of surface 3 for the y direction is printed as "R_y -1.589247", a second R_y. It stands in the
  place of K_y and is read as K_y.
- The patent prints the display as 19.11 x 25.48 mm, the same as in its other examples. The
  printed field of 57.82 x 34.52 degrees gives about 32 x 17.5 mm.
- The patent does not print the distance of the picture. With a picture 1 m in front of the eye
  the light spots are smaller than with parallel light (0.04 instead of 0.07 mm in the middle), so
  1 m is used.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.037 to
  0.186 mm (rms diameter).
- Focal length: the patent prints none for this example. 32.27 mm was traced with a ray close to
  the axial ray (in y it is 29.14 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
