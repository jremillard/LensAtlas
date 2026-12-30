# Laser scanning optics with a rotating lens mirror, example 5

- lens: US5771062A/example-5
- source: US5771062A
- example: Example 5, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder, tilted and decentered
- materials: refractive index
- configurations: 5
- object: infinity
- half_field_deg: 41.6
- wavelength_um: 0.78
- reading: AI

## Description

A small laser scanner by Seiko Epson: a cylinder lens, a rotating lens mirror and one toric lens. A
lens and a mirror are one block of glass or plastic that turns: the light enters through one face,
is thrown back inside at a flat face and leaves through a third one. So the turning part already is
a part of the lens, and few other lenses are needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. Across the scan line the radius is
  measured in the plane that contains the normal of the curve along the scan line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Refractive index is at 780 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 6.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 12, plane.

| position | a |
|---|---|
| 1 | 0 |
| 2 | 5.2 |
| 3 | 10.4 |
| 4 | 15.6 |
| 5 | 20.8 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | start plane in the incoming beam |
| 2 | toroid | y: infinity, x: 30 | 3 | 1.523613 |  |
| 3 | sphere | infinity | 58.7 | air |  |
| 4 | coordinate break |  | -10 |  | turn of the lens mirror about the point on its mirror face |
| 5 | toroid | y: -35.749, x: infinity | 10 | 1.523613 | lens mirror, entrance |
| 6 | sphere | infinity | 10 | 1.523613 | mirror face (the light goes straight on) |
| 7 | toroid | y: -41.074, x: infinity | 0 | air | exit |
| 8 | coordinate break |  | -10 |  |  |
| 9 | coordinate break |  | 50.759 |  | back to the axis |
| 10 | toroid | y: -1568.43, x: -70.3 | 14.952 | 1.523613 |  |
| 11 | toroid | y: -82.457, x: -18.232 | 154.288 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | a | 0 | 0 | decenter first |
| 8 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 0 | a | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the last surface to the drum, taken as the place where the light is sharp along the scan line | position 1 | 154.288 | mm | 0.6 | printed | data of Example 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: at the mirror face the light goes straight on. The lens mirror turns about
  the point where the axis meets its mirror face. The coordinate breaks in front of it turn the axes
  by the angle a of the turn, and the one behind it turns them by a once more; the middle beam has
  then turned by 2 a, as after a real mirror, and the lens behind stands on the axis again.
- Check with a ray trace that includes all terms, from the middle to the end of the line: along the
  scan line the focus is 0.2 mm in front of the drum to 0.3 mm behind it, across it 1.9 mm in front
  of the drum to 2.3 mm behind it. The beam lands 106.2 mm from the middle at the end of the line.
- The start plane is a choice. The beam in front of it is parallel; the cylinder lens makes a line
  focus near the mirror face.
- Field: the patent prints 2ω = 41.6 degrees, the whole angle over which the lens mirror turns.
- The table was read by an AI from the text of the patent and traced before it was taken.
