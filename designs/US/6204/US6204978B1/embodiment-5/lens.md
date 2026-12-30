# Folded close-up lens with 3 freeform mirrors in one block, 0.34x

- lens: US6204978B1/embodiment-5
- source: US6204978B1
- example: embodiment 5
- type: reproduction lens
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- numerical_aperture: 0.12
- wavelength_um: 0.58756
- reading: AI

## Description

One solid block that forms a smaller picture of an object close to it. The front and the last face
are round, and three curved mirrors stand between them. All mirrors are tilted and have no axis of
symmetry, only a plane. Together the picture is sharp in all directions, although each mirror
alone bends light more strongly in one direction than in the other. By Canon, from the patent
"Optical system".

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
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 13.1 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.12.
- Fields, object height in mm as (x, y): (0, 0), (0, 0.8), (0, -0.8), (0.6, 0), (0.6, 0.8), (0.6, -0.8).
- The middle of the light cone at the object is parallel to the axis.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 8.313 | 7 | 1.49171 / 57.4 | stop, surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -7.7291422 | mirror | mirror inside the prism, surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | 6.93 | mirror | mirror inside the prism, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -6.7614808 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 2.631 | -0.94 | air | surface 6 in the patent |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 |
|---|---|
| a | 8 |
| b | 8 |
| t (deg) | -30 |
| x^2 y^1 | -0.0118925 |
| x^0 y^3 | 0.0115307 |
| x^4 y^0 | -0.00163552 |
| x^2 y^2 | 0.00596174 |
| x^0 y^4 | 0.0608604 |

| term | surface 3 | surface 7 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0183177 | -0.0787746 |
| x^0 y^2 | -0.0337103 | -0.0566152 |
| x^2 y^1 | -3.476060E-05 | -3.566560E-04 |
| x^0 y^3 | 5.854110E-04 | -3.297150E-06 |
| x^4 y^0 | -1.606950E-04 | -9.312880E-05 |
| x^2 y^2 | -1.388560E-04 | -2.423490E-04 |
| x^0 y^4 | 8.440850E-05 | -1.492640E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -15 | 0 | 0 | decenter first |
| 4 | 0 | -2.0700873 | 15 | 0 | 0 | decenter first |
| 6 | 0 | -4 | 15 | 0 | 0 | decenter first |
| 8 | 0 | -1.8117333 | -15 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray from the middle of the object | object point (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- In the text of the patent the coefficients of this table are out of order: names and numbers do
  not stand side by side. Both ways to put them together were traced for every surface. Only one
  gives a sharp picture, and it is used.
- Two coefficients of surface 4 are both labeled C04. The first one, -1.63552e-03, stands at the
  place of C40 and is used as such.
- The patent gives the object 11.1 mm in front of its first surface, a plane that lies 2 mm in
  front of the block. So it is 13.1 mm away from the block, and there the picture is sharp.
- Check: cones of light with the printed aperture were traced from these object points to the
  image. They meet within 0.011 to 0.021 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
