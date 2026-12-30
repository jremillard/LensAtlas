# Laser scanning optics with a slanted beam, Table 3

- lens: US6445483B1/table-3
- source: US6445483B1
- example: Tables 3 and 4, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, even asphere, toroid or cylinder, tilted and decentered
- materials: refractive index
- configurations: 5
- object: finite
- half_field_deg: 31.7
- wavelength_um: 0.8
- reading: AI

## Description

The whole way of the light in a fast laser printer by Seiko Epson, from the laser to the drum. The
beam is much narrower than the face of the polygon and comes from above at a slant; two shaping
lenses form it and one long toric lens near the drum makes the scan even.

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
- Refractive index is at 800 nm, the wavelength of the laser.

## System

- Object: 28.3375 in front of surface 1.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.1
  at the object for drawings.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.8 um. The main one is 0.8 um.
- Image: surface 11, plane.

| position | a |
|---|---|
| 1 | 0 |
| 2 | -7.925 |
| 3 | -15.85 |
| 4 | -23.775 |
| 5 | -31.7 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.8 | 1.674099 |  |
| 2 | even asphere | -20.22298 | 10 | air |  |
| 3 | toroid | y: infinity, x: 77.6307 | 3 | 1.510776 |  |
| 4 | sphere | infinity | 150 | air |  |
| 5 | sphere | infinity | 0 | air | mirror face (the light goes straight on) |
| 6 | coordinate break |  | 20.07297 |  | the light turns by twice the turn of the polygon |
| 7 | sphere | -53.44928 | 6.857122 | 1.510776 |  |
| 8 | sphere | -39.69095 | 178.069908 | air |  |
| 9 | toroid | y: -833.43344, x: 31.28 | 4 | 1.485834 |  |
| 10 | toroid | y: -3157.29851, x: infinity | 91 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.220674 | -8.60423E-06 | 3.65084E-10 | 1.14095E-12 | 1.21341E-15 |
| 9 | 5.5431 | -5.29028E-09 | 0 | 0 | 0 |
| 10 | -181.526256 | -3.44144E-08 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | 0 | a | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the last surface to the drum, taken as the place where the light is sharp along the scan line | position 1 | 91 | mm | 0.93 | printed | Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: at the faces of the polygon the light goes straight on, and a coordinate
  break turns the axes by twice the turn of the polygon (column a).
- The polygon turns by 15.85 degrees to each side (printed: 31.7 degrees for the whole scan), so the
  light turns by 31.7 degrees at each face.
- Check with a ray trace that includes all terms, from the middle to the end of the line: along the
  scan line the focus is 0.7 to 5.8 mm behind the drum, across it 0.4 to 23.4 mm in front of the
  drum. The beam lands 153.0 mm from the middle at the end of the line. The face of the real polygon
  moves a little while it turns, which this table leaves out.
- The radius of S10 along the scan line is printed +3157.29851 in Table 3 and -3157.29851 in Table
  4. The minus sign is taken: the light is then sharper near the middle of the line, and the end of
  the line lies at 153 mm.
- Field: the polygon turns by 31.7 degrees from the start of the scan to its end (printed, 2ω).
- The table was read by an AI from the text of the patent and traced before it was taken.
