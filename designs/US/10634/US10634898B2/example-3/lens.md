# Stereo endoscope objective with wedge prisms, 10 elements, 1.29 mm, f/3.85

- lens: US10634898B2/example-3
- source: US10634898B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, conic, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.29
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

- Object at a distance of 100 from surface 1.
- Stop: surface 13.
- Aperture: 1 mm diameter at the stop.
- Half field: 45 degrees.
- Image: surface 25, plane. The picture is centered at y = -0.42.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 4.175 | 0.6 | 1.8830/40.7 | asphere |
| 2 | conic | 0.837 | 0.974 | air | asphere |
| 3 | sphere | -486.159 | 1 | 1.9229/18.9 |  |
| 4 | sphere | -1.281 | 0.4 | 1.8830/40.7 |  |
| 5 | sphere | -5.917 | 0.942 | air |  |
| 6 | sphere | -12.817 | 0.3 | 1.9229/18.9 |  |
| 7 | sphere | 3.314 | 0.8 | 1.4875/70.2 |  |
| 8 | sphere | -1.675 | 0.1 | air |  |
| 9 | sphere | infinity | 0.5 | 1.4875/70.2 | wedge prism |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0 | air | tilted face |
| 12 | coordinate break |  | 0.3 |  |  |
| 13 | sphere | infinity | 0 | air | stop |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | air |  |
| 16 | sphere | 6.676 | 1.2 | 1.8830/40.7 |  |
| 17 | sphere | -33.664 | 0.668 | air |  |
| 18 | sphere | -5.594 | 0.6 | 1.9229/18.9 |  |
| 19 | sphere | 30.538 | 1.4 | 1.8830/40.7 |  |
| 20 | sphere | -6.542 | 2.282 | air |  |
| 21 | sphere | 3.236 | 1.6 | 1.8943/30.4 |  |
| 22 | sphere | 12.049 | 0.483 | air |  |
| 23 | sphere | infinity | 0.75 | 1.5163/64.1 | plane-parallel plate |
| 24 | sphere | infinity | 0.1 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -3.2958 |
| 2 | -0.53767 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 10 | 0 | 0 | -11.68 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 11.68 | 0 | 0 | tilts first |
| 14 | -1.5 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.00516 | printed | data of Example 3 in text.md |
| yc | height y of the chief ray in the image | object point on the axis of the front group | -0.42 | mm | 0.01 | printed | Decentration of the image plane, Example 3, in text.md |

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
  With them taken out, TrueRay finds 1.2905 mm. The value along the bent way of the light is smaller.
