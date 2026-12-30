# Eyepiece for a head-worn display with a prism and three reflections, 49.22 mm

- lens: US5774268A/example-2
- source: US5774268A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 49.22
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism in front of the eye. The light is
reflected three times inside it. The table runs backwards, from the eye to the display. By
Olympus, from the patent "Head- or face-mounted image display apparatus".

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

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.36), (0, -11.36), (15, 0), (15, 11.36),
  (15, -11.36).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.003 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 869.459, x: 499.872 | -2.9561001 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -66.4154415 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: 122.586, x: 170.296 | -12.481468 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: 869.459, x: 499.872 | -2.9561001 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 9.9364049 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -1.918730E-08 | 1.933790E-11 | 0 | 0 | 2.1408 | -0.162968 | 0 | 0 |
| 7 | 0.177461 | 0.103169 | -1.913510E-08 | -1.785070E-12 | 0 | 0 | -0.687723 | 0.556786 | 0 | 0 |
| 9 | 0 | 0 | -1.918730E-08 | 1.933790E-11 | 0 | 0 | 2.1408 | -0.162968 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -56.188 | 0.723 | 0 | 0 | decenter first |
| 4 | 0 | 80.9821462 | -51.422 | 0 | 0 | decenter first |
| 6 | 0 | -27.9017238 | -40.679 | 0 | 0 | decenter first |
| 8 | 0 | -22.1162378 | 92.101 | 0 | 0 | decenter first |
| 10 | 0 | 80.9821462 | -51.422 | 0 | 0 | decenter first |
| 12 | 0 | -16.9848046 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Example 6 of this patent is the same lens as example 3 of US5748378A and is found there.
- The eccentricity Z counts from the first face of the prism for the faces and from the pupil for
  the display. With this the ray straight ahead meets the middle of the display within 0.006 mm;
  the patent does not say it.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.010 mm (rms diameter).
- Focal length: the patent prints none for this example. 49.22 mm was traced with a ray close to
  the axial ray (in y it is 55.26 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
