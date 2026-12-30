# Camera lens of one gradient index rod and a mirror that changes shape, near object, example R

- lens: US6618209B2/example-r-near
- source: US6618209B2
- example: example R, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 6.1
- f_number: 2.82
- half_field_deg: 26.2
- wavelength_um: 0.58756
- reading: AI

## Description

A very simple camera lens by Olympus. A thin mirror sends the light into a single rod with flat
ends, whose index falls from the middle to the edge. The mirror is flat for far objects. A voltage
bends it to focus on near ones. This file has the lens with the mirror for an object at 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface. At each mirror
  one coordinate break tilts the axes to the mirror, and the next one turns them on by the same
  angle and points z along the light again, so the light always runs towards +z between the
  mirrors.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distance from surface to surface along the middle ray and the tilt of each
  mirror against this ray. The shifts and tilts here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴, with r the distance from the axis of the surface in
  front of it.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 2.16.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.48), (0, -16.48), (21.53, 0), (21.53,
  16.48), (21.53, -16.48).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | reference plane |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.5355339 | mirror | mirror that changes its shape, surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 1 | air | stop, surface 2 in the patent |
| 6 | sphere | infinity | 10.4196 | gradient | surface 3 in the patent |
| 7 | sphere | infinity | 2.7002 | air | surface 4 in the patent |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.0035663 |
| x^0 y^2 | -0.0017743 |
| x^2 y^1 | -2.838600E-04 |
| x^0 y^3 | -2.250900E-04 |
| x^4 y^0 | -1.430200E-05 |
| x^2 y^2 | 8.773600E-05 |
| x^0 y^4 | -1.972900E-05 |
| x^4 y^1 | 1.345000E-06 |
| x^2 y^3 | 1.996800E-05 |
| x^0 y^5 | -1.248600E-06 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| gradient | 0.58756 | 1.7 | -0.0097233 | 4.981800E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 3.5355339 | -135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.053 | printed | image plane of the table of example R in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 11 um rms in the middle, up to 58 um at the middle of the sides of the picture and
  up to 87 um in its corners, for the full pupil. The rays close to the axis meet +0.037 mm from
  the image plane.
- Calculated focal length 6.415 mm in x and 6.414 mm in y, printed 6.1 mm.
- Entrance pupil diameter: focal length divided by F-number.
- The text prints the full angle of the corner. The half angles in x and y are split from it for a
  picture of 4 by 3, with the short side in the plane of the drawing as the text says.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-r, example-r-near. They are the same lens.
- The table prints the coefficients of the mirror for axes that point the other way. All signs are
  changed here, and those of the terms with odd powers of y once more. Then the near picture is
  sharp.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- Surface 1 is only a reference plane at the place of the mirror, square to the light that comes
  in. It is not in the patent.
- The patent names the two terms of the gradient N1 and N2: index = N0 + N1 r² + N2 r⁴.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
