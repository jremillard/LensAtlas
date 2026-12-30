# Laser scanning lens with a cylinder mirror, 2 elements, half field 48 degrees

- lens: US6118591A/table-5
- source: US6118591A
- example: Table 5, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, toroid or cylinder, sphere, tilted and decentered, mirror
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 209.8
- half_field_deg: 48
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji Photo Optical. A plastic lens with aspheric faces and a
glass lens with power across the scan line only, then a long cylinder mirror near the drum. Together
they image the face of the turning mirror onto the drum across the scan line, so that a tilted face
does no harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- After a mirror the light runs against z, so the thickness is negative.
- Refractive index: the text does not name the wavelength.

## System

- Object at infinity.
- Stop: 36.5 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 48 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um. It is an assumption, the usual laser.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -109.024 | 14.4 | 1.52675 |  |
| 2 | even asphere | -87.901 | 26.6 | air |  |
| 3 | toroid | y: infinity, x: -43.376 | 32 | 1.614977 |  |
| 4 | sphere | -180.668 | 40.15 | air |  |
| 5 | coordinate break |  | 0 |  | mirror at 43 degrees |
| 6 | toroid | y: infinity, x: -181.903 | 0 | mirror |  |
| 7 | coordinate break |  | -165.25 |  | back to the light |
| 8 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.4243 | -1.0257E-06 | 7.8737E-10 | -2.8244E-13 | 6.886E-18 |
| 2 | 1.3381 | -2.5258E-07 | 2.1942E-10 | 1.7566E-14 | -1.18285E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 43 | 0 | decenter first |
| 7 | 0 | 0 | 0 | 43 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification from the turning mirror to the drum across the scan line (size) | field 0 deg | 1 |  | 0.08 | printed | axial lateral magnification, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of -48 to 48 degrees with a ray trace that includes all terms: along the scan
  line the focus is 0.5 mm in front of the drum to 0.2 mm behind it, across it 0.4 mm in front of
  the drum to 1.0 mm behind it. The beam lands 175.86 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 0.97 in the
  middle.
- The last element is a long cylinder mirror. The text does not print the angle of the light at it.
  For a mirror hit straight on, the light would be sharp far from the drum in all eight tables; at
  43 degrees it is sharp on the drum in all of them, and the printed magnifications come out. So the
  mirror stands at 43 degrees here, turned about the scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.
