# Laser scanning optics with a rotating lens mirror, example 15

- lens: US5771062A/example-15
- source: US5771062A
- example: Example 15, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, toroid or cylinder, tilted and decentered, even asphere
- materials: refractive index
- configurations: 5
- object: finite
- half_field_deg: 38.6
- wavelength_um: 0.78
- reading: AI

## Description

A small laser scanner by Seiko Epson: a collimator, a cylinder lens, a rotating lens mirror and one
toric lens. A lens and a mirror are one block of glass or plastic that turns: the light enters
through one face, is thrown back inside at a flat face and leaves through a third one. So the
turning part already is a part of the lens, and few other lenses are needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The surface with aspheric terms is
  its curve in the YZ plane turned about an axis parallel to y; the second radius counts from its
  vertex.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Refractive index is at 780 nm, the wavelength of the laser.

## System

- Object: 9.971 in front of surface 1.
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.1
  at the object for drawings.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 13, plane.

| position | a |
|---|---|
| 1 | 0 |
| 2 | 4.825 |
| 3 | 9.65 |
| 4 | 14.475 |
| 5 | 19.3 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2 | 1.523613 |  |
| 2 | sphere | -5.236 | 11.883 | air |  |
| 3 | toroid | y: infinity, x: 24.885 | 3 | 1.523613 |  |
| 4 | sphere | infinity | 30.617 | air |  |
| 5 | coordinate break |  | -10 |  | turn of the lens mirror about the point on its mirror face |
| 6 | toroid | y: -35.088, x: infinity | 10 | 1.51 | lens mirror, entrance |
| 7 | sphere | infinity | 10 | 1.51 | mirror face (the light goes straight on) |
| 8 | sphere | infinity | 0 | air | exit |
| 9 | coordinate break |  | -10 |  |  |
| 10 | coordinate break |  | 80 |  | back to the axis |
| 11 | toroid | y: -63.2, x: 62.74 | 10 | 1.52 |  |
| 12 | toroid | y: -49.571, x: -39.041 | 115 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 1.033837E-07 | -3.029096E-11 | 7.816046E-15 | -3.336982E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | a | 0 | 0 | decenter first |
| 9 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 0 | a | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the last surface to the drum, taken as the place where the light is sharp along the scan line | position 1 | 115 | mm | 1.38 | printed | data of Example 15, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: at the mirror face the light goes straight on. The lens mirror turns about
  the point where the axis meets its mirror face. The coordinate breaks in front of it turn the axes
  by the angle a of the turn, and the one behind it turns them by a once more; the middle beam has
  then turned by 2 a, as after a real mirror, and the lens behind stands on the axis again.
- Check with a ray trace that includes all terms, from the middle to the end of the line: along the
  scan line the focus is 0.8 to 1.2 mm in front of the drum, across it 0.1 mm in front of the drum
  to 0.2 mm behind it. The beam lands 106.0 mm from the middle at the end of the line.
- The distance of 30.617 mm from the cylinder lens is taken as the way to the mirror face, not to
  the entrance face of the lens mirror. The light is then sharp on the drum; with 10 mm more it
  would be sharp 87 to 128 mm in front of it. The other examples count to the entrance face.
- The first face of the last lens is a curve along the scan line that is turned about an axis
  parallel to y (text). The second face is a circle across the scan line that is turned about an
  axis parallel to x.
- Field: the patent prints 2ω = 38.6 degrees, the whole angle over which the lens mirror turns.
- The table was read by an AI from the text of the patent and traced before it was taken.
