# Stereo endoscope objective with wedge prisms, 10 elements, 1.07 mm, f/3.85

- lens: US10634898B2/example-6
- source: US10634898B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, conic, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.07
- f_number: 3.85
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

- Object at a distance of 15 from surface 1.
- Stop: surface 9.
- Aperture: 1.2 mm diameter at the stop.
- Half field: 45 degrees.
- Image: surface 28, plane. The picture is centered at y = -0.5.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.8830/40.7 |  |
| 2 | conic | 0.65 | 0.146 | air | asphere |
| 3 | sphere | 1.578 | 1 | 1.6923/26.0 |  |
| 4 | sphere | -0.701 | 0.4 | 1.8830/40.7 |  |
| 5 | sphere | 48.345 | 1.066 | air |  |
| 6 | sphere | 5.635 | 0.4 | 1.8911/32.8 |  |
| 7 | sphere | 1.442 | 1 | 1.6682/52.9 |  |
| 8 | sphere | -1.759 | 0.05 | air |  |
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
| 19 | sphere | 2.608 | 2 | 1.8214/43.2 |  |
| 20 | sphere | -3.428 | 0.5 | 1.9018/26.2 |  |
| 21 | sphere | 1.541 | 1.188 | air |  |
| 22 | sphere | 3.009 | 1.2 | 1.8830/40.7 |  |
| 23 | sphere | -7.744 | 0.6 | air |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | 0 | 1.8830/40.7 | tilted face |
| 26 | coordinate break |  | 0.5 |  |  |
| 27 | sphere | infinity | 0.1 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1.0275 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 11 | 0 | 0 | 10 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -10 | 0 | 0 | tilts first |
| 14 | 0 | 0 | -6.259 | 6.391 | 0 | decenter first |
| 16 | 0 | 0 | 6.259 | -6.391 | 0 | tilts first |
| 17 | -1.1 | 0 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 0 | 0 | 10.417 | 0 | decenter first |
| 26 | 0 | 0 | 0 | -10.417 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.07 | mm | 0.00428 | printed | data of Example 6 in text.md |
| yc | height y of the chief ray in the image | object point on the axis of the front group | -0.5 | mm | 0.01 | printed | Decentration of the image plane, Example 6, in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has two equal front groups beside each other, one for each eye, and one rear group
  for both. This file has the way of one light bundle. Wedge prisms send the two pictures one above
  the other onto one sensor.
- Tilts: the patent counts α the other way round. With the signs used here the picture lies at the
  printed place, y = -0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed focal length `f` is that of the straightened system: the patent says that it takes all shifts and tilts out for it.
  With them taken out, TrueRay finds 1.0695 mm. The value along the bent way of the light is a little larger.
