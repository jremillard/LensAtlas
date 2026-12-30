# Eyepiece for a head-worn display with a prism and lenses, 53.04 mm

- lens: US5768024A/example-15
- source: US5768024A
- example: Example 15, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 53.04
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. A plastic prism in front of the eye, with one mirror
face and faces of different curvature in x and y, and more lenses next to it. The table runs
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
- The patent gives the place of each surface as Y, Z and the angle theta, in the axes of the
  surface before it or of the surface it names. The shifts, tilts and distances here were
  calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 53.1 | air | stop, surface 1 in the patent |
| 2 | sphere | 57.773 | 30.279 | 1.5046 / 68.53 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | anamorphic asphere | y: -313.753, x: -198.345 | -37.3822397 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -81.742 | -8.179 | 1.487 / 70.4 | surface 4 in the patent |
| 7 | sphere | 830.592 | -15.9062041 | air | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 22.001 | -28.703 | 2.389200E-07 | 6.427890E-11 | 0 | 0 | -0.596766 | -0.434327 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.651 | -36.34 | 0 | 0 | decenter first |
| 5 | 0 | -7.8672596 | -47.75 | 0 | 0 | decenter first |
| 8 | 0 | -10.5259072 | 33.2 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length in y divided by the focal length in x, for the lens unfolded along the ray through the middle, all surfaces square to it | radii of each surface in the two directions, distances along the ray | 1.27 |  | 0.01 | printed | last line of the example, f_y /f_x |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the distance of the picture. Parallel light is used here. With a
  picture about 2 m in front of the eye the light spots would be smaller, about 0.02 mm.
- The patent counts each place in the axes of the surface before it, or of the surface it names.
  With this and the unfolded lens the printed ratio f_y /f_x = 1.27 comes out as 1.269.
- The ray straight ahead meets the display 0.17 mm from the point that the table gives as its
  place. The patent does not say where on the display this point is.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.061 to
  0.124 mm (rms diameter).
- Focal length: the patent prints none for this example. 53.04 mm was traced with a ray close to
  the axial ray (in y it is 52.29 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
