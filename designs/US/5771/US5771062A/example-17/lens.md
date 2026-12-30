# Laser scanning optics with a polygon and one lens

- lens: US5771062A/example-17
- source: US5771062A
- example: Example 17, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder, tilted and decentered, even asphere
- materials: refractive index
- configurations: 5
- object: finite
- half_field_deg: 20.2
- wavelength_um: 0.78
- reading: AI

## Description

A small laser scanner by Seiko Epson: a collimator, a cylinder lens, a plain polygon and one toric
lens. The lens is a single plastic lens with an aspheric curve along the scan line, small and close
to the polygon.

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

- Object: 9.289 in front of surface 1.
- Stop: surface 6.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.1
  at the object for drawings.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 10, plane.

| position | a |
|---|---|
| 1 | 0 |
| 2 | 2.525 |
| 3 | 5.05 |
| 4 | 7.575 |
| 5 | 10.1 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2 | 1.523613 |  |
| 2 | sphere | -5.236 | 3 | air |  |
| 3 | toroid | y: infinity, x: 38.878 | 3 | 1.523613 |  |
| 4 | sphere | infinity | 50 | air |  |
| 5 | coordinate break |  | 0 |  | turn of the mirror |
| 6 | sphere | infinity | 0 | air | mirror face (the light goes straight on) |
| 7 | coordinate break |  | 60 |  | back to the axis |
| 8 | toroid | y: -17.644, x: 310.295 | 5 | 1.51922 |  |
| 9 | toroid | y: -27.044, x: -24.743 | 150 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.30231 | 1.58211E-06 | -1.1484E-08 | 4.63083E-11 | -6.44931E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | a | 0 | 0 | decenter first |
| 7 | 0 | 0 | a | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the last surface to the drum, taken as the place where the light is sharp along the scan line | position 1 | 150 | mm | 1.85 | printed | data of Example 17, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: at the mirror face the light goes straight on, and the two coordinate
  breaks turn the axes by the angle a of the turn of the polygon each. The printed 40.4 degrees are
  the whole angle of view; the polygon turns by half of it.
- Check with a ray trace that includes all terms, from the middle to the end of the line: along the
  scan line the focus is 0.5 to 3.2 mm in front of the drum, across it 1.4 mm in front of the drum
  to 0.6 mm behind it. The beam lands 100.3 mm from the middle at the end of the line.
- The first face of the last lens is a curve along the scan line that is turned about an axis
  parallel to y (text). The second face is a circle across the scan line that is turned about an
  axis parallel to x.
- Field: the patent prints 2ω = 40.4 degrees, the whole view angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
