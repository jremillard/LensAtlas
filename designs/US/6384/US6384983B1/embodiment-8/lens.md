# See-through prism for a head-worn display

- lens: US6384983B1/embodiment-8
- source: US6384983B1
- example: Embodiment 8, table 8, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform Zernike, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 28.5
- wavelength_um: 0.58756
- reading: AI

## Description

The view to the outside through the eyepiece of Embodiment 4, by Canon. A second prism is put on
the mirror face of the eyepiece. Together they work like a bent plate of glass, so the outside
looks as it is. The light runs forward here, from the outside to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a shift in y, a tilt and a distance along z for each surface, all in the axes
  of surface 1. The places and tilts here were calculated from these numbers. A positive tilt of
  the patent turns the z axis towards +y, so its sign is the other way here.
- Zernike terms: the sum of the coefficients times Z_j(r, t) is added to the conic z = c r² / (1 +
  sqrt(1 - (1+K) c² r²)), with r in mm (r_norm = 1) and t the angle from the x axis. The order
  `codev` counts n = 0, 1, 2 and so on; within one n first cos(n t), cos((n-2) t) and so on down
  to m = 0 or 1, then sin with rising m. So Z4 = r² cos 2t, Z5 = 2r² - 1. The patent numbers them
  one higher: its c5 is Z4. Its c1 is K.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.06), (0, -18.06), (23.5, 0), (23.5, 18.06),
  (23.5, -18.06).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | Zernike | infinity | 7.4903415 | 1.571 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | Zernike | 0.22716 | 0 | 1.571 / 33.8 | surface 3 in the patent |
| 6 | Zernike | 0.22716 | 7.9929678 | 1.571 / 33.8 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | Zernike | 662.03558 | 24.1823362 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 23.637 | air | surface 6 in the patent |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | -1.2714e+13 | -1.2714e+13 | 329.61 |
| r_norm | 1 | 1 | 1 | 1 |
| order | codev | codev | codev | codev |
| Z4 | 0.0019999 | 0.0012936 | 0.0012936 | 0.0025107 |
| Z5 | 0.0012851 | 0.0038853 | 0.0038853 | 4.557900E-04 |
| Z9 | 1.938300E-05 | 7.698900E-06 | 7.698900E-06 | 4.483400E-06 |
| Z10 | 6.489600E-06 | -5.798800E-06 | -5.798800E-06 | -7.675100E-06 |
| Z11 | -1.658300E-07 | -2.816900E-07 | -2.816900E-07 | -6.105300E-07 |
| Z12 | -3.471200E-08 | 2.394800E-07 | 2.394800E-07 | 1.468100E-08 |
| Z13 | 1.217100E-07 | 3.480500E-08 | 3.480500E-08 | 9.405700E-08 |
| Z19 | -1.049800E-09 | -7.462000E-11 | -7.462000E-11 | 7.236200E-09 |
| Z20 | 9.035000E-10 | -6.934200E-10 | -6.934200E-10 | -7.998700E-10 |
| Z21 | 1.688600E-09 | 6.279900E-09 | 6.279900E-09 | 3.763100E-09 |
| Z22 | 4.210400E-12 | 3.972200E-11 | 3.972200E-11 | 4.787700E-11 |
| Z23 | 4.001100E-12 | 3.542900E-12 | 3.542900E-12 | 1.683300E-11 |
| Z24 | 2.258000E-11 | -7.357200E-11 | -7.357200E-11 | 7.937500E-11 |
| Z25 | -1.008000E-11 | 3.043300E-11 | 3.043300E-11 | -4.540800E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 10.303 | 5.975 | 0 | 0 | decenter first |
| 4 | 0 | -10.9578259 | -26.905 | 0 | 0 | decenter first |
| 7 | 0 | -6.4648728 | 27.289 | 0 | 0 | decenter first |
| 9 | 0 | 7.2811798 | -6.359 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_center_2 | place y where the ray meets surface 2 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | -9.681 | mm | 0.006 | printed | Table 8, hit points |
| y_center_3 | place y where the ray meets surface 3 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | 1.914 | mm | 0.006 | printed | Table 8, hit points |
| y_center_4 | place y where the ray meets surface 4 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | 1.914 | mm | 0.006 | printed | Table 8, hit points |
| y_center_5 | place y where the ray meets surface 5 of the patent, in the axes of that surface | ray that leaves on the axis at the eye | 4.586 | mm | 0.006 | printed | Table 8, hit points |

## Printed but not compared

- Local radii and focal lengths along three rays, and tables of local radii: see text.md. They
  were used to check the numbers.

## Notes

- The light through the prism starts 0.68 mm above the axis in front and leaves on the axis, at
  the eye (surface 7).
- The two prisms touch at the surfaces 3 and 4 of the patent, which are half-transparent.
- Check: parallel light leaves parallel. The focal lengths traced near the axial ray are longer
  than 15 m.
- Surface 3 (and its partner) has a radius of about 0.227 mm with a huge conic constant. Together
  both give a plane: the shape is made by the free-form terms alone.
- A face that is used more than once has a row for each pass.
- Indices of mirrors are printed with a minus sign in the patent.
- The real pupil is the eye at the end, 74.6 mm behind surface 1. The file takes surface 1, which
  changes nothing for the expected values.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
