# Eyepiece for a head-worn display with a prism, 46.87 mm

- lens: US5768024A/example-2
- source: US5768024A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 46.87
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. A plastic prism in front of the eye, with one mirror
face and faces of different curvature in x and y. The table runs backwards, from the eye to the
display. By Olympus, from the patent "Image display apparatus".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30.048 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 74.481 | 35.475 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -276.247, x: -169.609 | -34.1982512 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | -16.9251055 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 4.69544 | 22.4925 | 4.763250E-13 | 3.658770E-11 | 0 | 0 | -64.7839 | 0.25757 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.504 | 12.7 | 0 | 0 | decenter first |
| 4 | 0 | -13.949 | -30 | 0 | 0 | decenter first |
| 6 | 0 | 11.7168914 | -50.93 | 0 | 0 | decenter first |
| 8 | 0 | 1.7894038 | 36.98 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length in y divided by the focal length in x, for the lens unfolded along the ray through the middle, all surfaces square to it | radii of each surface in the two directions, distances along the ray | 1.37 |  | 0.01 | printed | last line of the example, f_y /f_x |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent counts each place in the axes of the surface before it, or of the surface it names.
  With this and the unfolded lens the printed ratio f_y /f_x = 1.37 comes out as 1.375.
- The ray straight ahead meets the display 1.00 mm from the point that the table gives as its
  place. The patent does not say where on the display this point is.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.143 to
  0.619 mm (rms diameter).
- Focal length: the patent prints none for this example. 46.87 mm was traced with a ray close to
  the axial ray (in y it is 47.99 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
