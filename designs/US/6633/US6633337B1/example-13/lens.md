# Eyepiece of an electronic camera, prism with a concave mirror, 22 mm

- lens: US6633337B1/example-13
- source: US6633337B1
- example: Example 13 in text.md
- type: eyepiece, prism with a mirror
- elements: 1
- surfaces: sphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.145
- half_field_deg: 17.5 in x, 13.3 in y
- wavelength_um: 0.5876
- reading: AI

## Description

The electronic viewfinder of a small camera by Olympus. A plastic block with a half mirror inside
and a concave mirror on one side enlarges a small display for the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Tilts: a coordinate break turns the axes about x. After a mirror the thickness changes its sign.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (17.5, 0).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 10 | 1.4922 / 57.5 | prism, front face |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | 0 | mirror | half mirror inside the prism |
| 5 | coordinate break |  | -12 |  |  |
| 6 | sphere | 52.292 | 20 | mirror | concave mirror on the prism |
| 7 | sphere | 9.711 | 4.78 | air | prism, light goes out |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.145 | mm | 0.002 | printed | example 13 in text.md |
| image | paraxial image from the last surface | object at the given distance | 4.78 | mm | 0.07 | printed | table of example 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture far away. Traced from the eye, the light runs towards
  a point 1000 behind surface 1, so the object distance is negative.
- The half mirror stands at 45 degrees. The light is reflected there, goes to the concave mirror,
  and comes back through the half mirror. The second pass has no row of its own, because the glass
  is the same on both sides.
- The calculated focal length is the printed one within 0.001.
- The printed distance to the display is 0.06 longer than the calculated one.
- The table was read by an AI from the text of the patent and traced before it was taken.
