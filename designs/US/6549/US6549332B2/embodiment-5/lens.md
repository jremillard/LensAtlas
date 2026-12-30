# Folded close-up lens with freeform mirrors, 1:1

- lens: US6549332B2/embodiment-5
- source: US6549332B2
- example: embodiment 5
- type: reproduction lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 8.36
- magnification: 1
- numerical_aperture: 0.15
- wavelength_um: 0.58756
- reading: AI

## Description

A lens that forms a picture of a small object in its natural size. It consists of blocks with five
curved mirrors inside. The mirrors are tilted and have no axis of symmetry, only a plane. By
Canon, from the patent "Reflecting optical system".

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.15.
- Fields, object height in mm as (x, y): (0, 0), (0, 2), (0, -2), (1.5, 0), (1.5, 2), (1.5, -2).
- The middle of the light cone at the object is parallel to the axis.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -12.533 | 7 | 1.51633 / 64.15 | surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -9.7117083 | mirror | mirror inside the prism, surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 9.326203 | mirror | mirror inside the prism, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -10.3382423 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 9.33 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -9.612617 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -18.546 | -4.15 | air | surface 8 in the patent |
| 14 | sphere | infinity | -7.8 | air | stop, surface 9 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0225191 | -0.01131 | -0.0321814 | -0.00694429 | -0.0308134 |
| x^0 y^2 | -0.0211301 | -0.00684044 | -0.027505 | -0.0157952 | -0.0263297 |
| x^2 y^1 | 9.470050E-04 | -0.00257167 | 3.450610E-04 | -0.00593952 | 7.975960E-04 |
| x^0 y^3 | 7.858320E-05 | -0.0013654 | 3.570060E-06 | 0.00130589 | 2.349300E-04 |
| x^4 y^0 | -2.282170E-05 | -3.740810E-05 | -2.773350E-05 | -1.190820E-04 | -2.975530E-05 |
| x^2 y^2 | -1.093380E-04 | 1.018700E-04 | -4.961410E-05 | 0.00111449 | -1.325320E-05 |
| x^0 y^4 | 7.746410E-07 | -1.898040E-04 | -2.730070E-05 | -2.591290E-04 | -3.559510E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 4 | 0 | -5.1652319 | 4 | 0 | 0 | decenter first |
| 6 | 0 | -5.8270866 | 12 | 0 | 0 | decenter first |
| 8 | 0 | -3.7627844 | 12 | 0 | 0 | decenter first |
| 10 | 0 | -5.83 | 16 | 0 | 0 | decenter first |
| 12 | 0 | -2.7563736 | -16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | object points (0, 2) and (0, -2) | 2 | mm | 0.04 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | object point (1.5, 0) | 1.5 | mm | 0.03 | printed | head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 8.36 | mm | 0.033 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: cones of light with the printed aperture were traced from these object points to the
  image. They meet within 0.017 to 0.031 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
