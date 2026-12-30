# Headset eyepiece with 4 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-16
- source: US7019909B2
- example: sixteenth numerical example
- type: headset eyepiece
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 24.9
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a headset. It shows a small display of 10 x 7.5 mm as a large picture far away, 50
degrees over the diagonal. The light is thrown to and fro inside a thin prism with curved faces,
four reflections in all, and passes the same faces several times. One mirror stands behind the
prism, and small lenses sit next to the display. The list starts at the eye and runs to the
display. By Canon, from the patent "Optical system, image display apparatus, and image taking
apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  the pupil of the eye, with Z along the line of sight. It counts tilts counterclockwise, with z
  to the right and y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the shapes with the coefficients c4 to c14 of fixed
  combinations of x and y, and calls K c1 or k. They were multiplied out into plain powers here.
  Their constant part moves the whole surface along its z axis, it is in the thicknesses.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.4348796 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -828.7149 | 13.9451497 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -93.433 | -13.5025147 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -828.7149 | 17.0358963 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -91.0518 | 2.0002872 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -100 | -1.9990521 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -91.0518 | -30.7559842 | 1.5709 / 33.8 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -828.7149 | 13.9451497 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -93.433 | 9.121767 | 1.5709 / 33.8 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | -19.5305 | 0.8737533 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | 11.4838 | 14.4548899 | 1.5709 / 33.8 | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | -19.382 | 7.4963209 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | -2.1849 | -7.563 | -2.1849 | 1.1572 | 1.1572 | -2.1849 | -7.563 | -0.33189 | -0.75154 | -2.2467 |
| x^0 y^1 | 1.475000E-06 | 1.331600E-05 | 1.475000E-06 | -1.301520E-05 | -1.301520E-05 | 1.475000E-06 | 1.331600E-05 | -1.852560E-04 | 2.168600E-04 | -1.435120E-04 |
| x^2 y^0 | -8.506915E-04 | -0.00112661 | -8.506915E-04 | -9.806971E-05 | -9.806971E-05 | -8.506915E-04 | -0.00112661 | 0.00244263 | 0.00172762 | -0.00656953 |
| x^0 y^2 | 0.00133276 | 4.460656E-04 | 0.00133276 | 0.00207384 | 0.00207384 | 0.00133276 | 4.460656E-04 | 0.00535202 | -3.887806E-04 | -0.00839095 |
| x^2 y^1 | -2.043480E-05 | -1.184880E-05 | -2.043480E-05 | -1.814820E-05 | -1.814820E-05 | -2.043480E-05 | -1.184880E-05 | 2.971485E-04 | -3.228046E-04 | -8.779200E-05 |
| x^0 y^3 | 3.861600E-06 | -2.268240E-05 | 3.861600E-06 | 3.207980E-05 | 3.207980E-05 | 3.861600E-06 | -2.268240E-05 | 2.714625E-04 | -3.261185E-04 | 3.162880E-04 |
| x^4 y^0 | -1.663704E-07 | 6.681640E-07 | -1.663704E-07 | 3.213020E-07 | 3.213020E-07 | -1.663704E-07 | 6.681640E-07 | 2.055486E-05 | -1.416960E-05 | 4.500620E-05 |
| x^2 y^2 | -2.970000E-08 | 1.007808E-06 | -2.970000E-08 | -8.901720E-07 | -8.901720E-07 | -2.970000E-08 | 1.007808E-06 | 5.646420E-05 | 2.792160E-05 | 1.962564E-04 |
| x^0 y^4 | -2.341616E-07 | 1.978520E-07 | -2.341616E-07 | 1.705260E-07 | 1.705260E-07 | -2.341616E-07 | 1.978520E-07 | 1.736134E-05 | -3.017280E-05 | 8.610200E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.2240027 | -1.28 | 0 | 0 | decenter first |
| 4 | 0 | -2.1311106 | 25.523 | 0 | 0 | decenter first |
| 6 | 0 | -4.0854532 | -25.523 | 0 | 0 | decenter first |
| 8 | 0 | 25.7774901 | -51.04 | 0 | 0 | decenter first |
| 10 | 0 | 0.0004741 | 2 | 0 | 0 | decenter first |
| 12 | 0 | -0.0702828 | -2 | 0 | 0 | decenter first |
| 14 | 0 | -2.9614512 | 51.04 | 0 | 0 | decenter first |
| 16 | 0 | -2.1311106 | 25.523 | 0 | 0 | decenter first |
| 18 | 0 | -15.6488444 | 33.679 | 0 | 0 | decenter first |
| 20 | 0 | 0.5498394 | 11.06 | 0 | 0 | decenter first |
| 22 | 0 | 0.7323242 | -9.489 | 0 | 0 | decenter first |
| 24 | 0 | -0.000407 | -5.753 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 1 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 1 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 22.7789 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The middle ray meets the display plane at y = 0.06 in the axes of this plane. The middle of the
  picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.053 to 0.257 mm (rms diameter).
- This is not very sharp. No single misprint was found that explains it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
