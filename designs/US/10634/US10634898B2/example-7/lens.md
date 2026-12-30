# Stereo endoscope objective with wedge prisms, 10 elements, 1.04 mm

- lens: US10634898B2/example-7
- source: US10634898B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, conic, tilted and decentered, grating
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.04
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective with wedge prisms from the patent "Steroscopic imaging optical system,
steroscopic imaging aparatus, and endoscope" by OLYMPUS CORPORATION. It has 10 lens elements. Two
pictures for the two eyes share one sensor. A tilted glass face behind the stop bends the light up
or down, and the axis moves sideways to the rear group in common. A test of tilted and shifted
surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.
- Grating: the lines are parallel to y and equally spaced along x. In the medium of each side, n
  sin(out) - n sin(in) = order x wavelength x line density, in the XZ plane.

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 9.
- Aperture: 1.2 mm diameter at the stop.
- Half field: 45 degrees.
- Image: surface 26, plane. The picture is centered at y = -0.5.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.8830/40.7 |  |
| 2 | conic | 0.62 | 0.146 | air | asphere |
| 3 | sphere | 1.594 | 1 | 1.6592/28.1 |  |
| 4 | sphere | -0.793 | 0.4 | 1.8830/40.7 |  |
| 5 | sphere | -4.141 | 1.066 | air |  |
| 6 | sphere | 7.965 | 0.4 | 1.8830/40.7 |  |
| 7 | sphere | 1.641 | 1 | 1.6229/43.5 |  |
| 8 | sphere | -1.734 | 0.05 | air |  |
| 9 | sphere | infinity | 0.05 | air | stop |
| 10 | sphere | infinity | 0.5 | 1.7172/24.7 | wedge prism |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 0 | 1.8303/42.8 | tilted face |
| 13 | coordinate break |  | 0.6 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | air | tilted face |
| 16 | coordinate break |  | 0.2 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 0 | air |  |
| 19 | sphere | 3.097 | 2 | 1.8830/40.7 |  |
| 20 | sphere | -2.923 | 0.5 | 1.9229/18.9 |  |
| 21 | sphere | 2.243 | 1.515 | air |  |
| 22 | sphere | 2.202 | 1.2 | 1.9105/22.5 |  |
| 23 | sphere | 17.968 | 0.273 | air |  |
| 24 | grating | infinity | 0.5 | 1.8830/40.7 | 333 lines/mm, order 1, in x |
| 25 | sphere | infinity | 0.1 | air |  |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.98312 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 11 | 0 | 0 | 10 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -10 | 0 | 0 | tilts first |
| 14 | 0 | 0 | -7.301 | 6.367 | 0 | decenter first |
| 16 | 0 | 0 | 7.301 | -6.367 | 0 | tilts first |
| 17 | -1.1 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.00416 | printed | data of Example 7 in text.md |
| yc | height y of the chief ray in the image | object point on the axis of the front group | -0.5 | mm | 0.01 | printed | Decentration of the image plane, Example 7, in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has two equal front groups beside each other, one for each eye, and one rear group
  for both. This file has the way of one light bundle. Wedge prisms send the two pictures one above
  the other onto one sensor.
- Tilts: the patent counts α the other way round. With the signs used here the picture lies at the
  printed place, y = -0.5 mm.
- Grating: the patent prints the order 1 and the pitch 0.003003 mm. The direction is not printed.
  The lines are taken to run along y, because the grating stands where Example 6 has a wedge prism
  that turns the light along x; the sign that brings the light closer to the perpendicular is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed focal length `f` is that of the straightened system: the patent says that it takes all shifts and tilts out for it.
  Here the grating stays, so the value cannot be compared. The value along the bent way of the light is smaller.
