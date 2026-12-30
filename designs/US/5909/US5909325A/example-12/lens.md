# Eyepiece for a head-worn display with a prism and four reflections, 40.85 mm

- lens: US5909325A/example-12
- source: US5909325A
- example: Example 12, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 40.85
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism in front of the eye. The light is
reflected four times inside it and the same faces are used more than once. The table runs
backwards, from the eye to the display. By Olympus, from the patent "Image display apparatus".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | air | stop, surface 1 in the patent |
| 2 | sphere | -105.56915 | 9 | 1.5254 / 56.25 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | anamorphic asphere | y: -104.07077, x: -125.75475 | -7.7942286 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -105.56917 | 13 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | -69.93281 | -12.9481297 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | -105.56917 | 13 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | -69.93281 | 4.7106165 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.353280E-06 | 8.313260E-10 | -3.169600E-13 |
| 12 | 0 | -1.353280E-06 | 8.313260E-10 | -3.169600E-13 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 4.507240E-07 | -1.729570E-19 | 0 | 0 | 0.068224 | -2777.31 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 30 | 0 | 0 | decenter first |
| 5 | 0 | -4.5 | -30 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -5.12 | 0 | 0 | decenter first |
| 9 | 0 | 1.1601457 | 5.12 | 0 | 0 | decenter first |
| 11 | 0 | 0 | -5.12 | 0 | 0 | decenter first |
| 13 | 0 | 47.3635972 | -20.9 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints BP of surface 3 as "-0277731 x 10^4". The decimal point is lost: -0.277731 x
  10^4.
- The faces without a tilt in the table stand square to the axis of the eye. With this the ray
  straight ahead meets the middle of the display within 0.003 mm.
- The patent does not print the distance of the picture. With parallel light all light spots are
  0.11 mm wide, the same over the whole field; with a picture 1 m in front of the eye they are
  0.01 to 0.05 mm on average. So 1 m is used.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.038 to
  0.059 mm (rms diameter).
- Focal length: the patent prints none for this example. 40.85 mm was traced with a ray close to
  the axial ray (in y it is 35.74 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
