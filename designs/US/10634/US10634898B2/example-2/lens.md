# Stereo endoscope objective with wedge prisms, 10 elements, 1.29 mm, f/3.33

- lens: US10634898B2/example-2
- source: US10634898B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, conic, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.29
- f_number: 3.33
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

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 6.
- Aperture: 1 mm diameter at the stop.
- Half field: 45 degrees.
- Image: surface 25, plane. The picture is centered at y = -0.42.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 4.038 | 0.6 | 1.8830/40.7 | asphere |
| 2 | conic | 0.92 | 0.904 | air | asphere |
| 3 | sphere | 519.737 | 1 | 1.9229/18.9 |  |
| 4 | sphere | -1.493 | 0.4 | 1.8830/40.7 |  |
| 5 | sphere | -8.396 | 1.236 | air |  |
| 6 | sphere | infinity | 0.1 | air | stop |
| 7 | sphere | -18.475 | 0.3 | 1.9229/18.9 |  |
| 8 | sphere | 4.639 | 0.8 | 1.4875/70.2 |  |
| 9 | sphere | -1.89 | 0.1 | air |  |
| 10 | sphere | infinity | 0.5 | 1.4875/70.2 | wedge prism |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 0 | air | tilted face |
| 13 | coordinate break |  | 0.3 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | air |  |
| 16 | sphere | 6.088 | 1.2 | 1.8830/40.7 |  |
| 17 | sphere | -60.708 | 0.561 | air |  |
| 18 | sphere | -6.409 | 0.6 | 1.9229/18.9 |  |
| 19 | sphere | 20.191 | 1.4 | 1.8830/40.7 |  |
| 20 | sphere | -7.575 | 2.1 | air |  |
| 21 | sphere | 3.091 | 1.6 | 1.8921/32.0 |  |
| 22 | sphere | 10.903 | 0.448 | air |  |
| 23 | sphere | infinity | 0.75 | 1.5163/64.1 | plane-parallel plate |
| 24 | sphere | infinity | 0.1 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -2.2135 |
| 2 | -0.53147 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 11 | 0 | 0 | -12.07 | 0 | 0 | decenter first |
| 13 | 0 | 0 | 12.07 | 0 | 0 | tilts first |
| 14 | -1.5 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.00516 | printed | data of Example 2 in text.md |
| yc | height y of the chief ray in the image | object point on the axis of the front group | -0.42 | mm | 0.01 | printed | Decentration of the image plane, Example 2, in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has two equal front groups beside each other, one for each eye, and one rear group
  for both. This file has the way of one light bundle. Wedge prisms send the two pictures one above
  the other onto one sensor.
- Tilts: the patent counts α the other way round. With the signs used here the picture lies at the
  printed place, y = -0.42 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed focal length `f` is that of the straightened system: the patent says that it takes all shifts and tilts out for it.
  With them taken out, TrueRay finds 1.2888 mm. The value along the bent way of the light is smaller.
