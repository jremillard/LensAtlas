# Laser printer lens for three colors, 4 elements, 426 mm

- lens: US6064417A/f-theta-lens
- source: US6064417A
- example: The lens 70 of TABLE 1A with the cylinder mirror 80, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, tilted and decentered, toroid or cylinder, mirror
- materials: glass types
- configurations: 1
- object: infinity
- focal_length_mm: 426.4
- half_field_deg: 27
- wavelength_um: 0.532
- reading: AI

## Description

An f-theta lens by Kodak for a photo printer with a red, a green and a blue laser. All faces are
spheres on ordinary glass, and the three colors are sharp in the same plane (apochromat). The colors
land at slightly different heights; the printer makes good for that by its timing. A cylinder mirror
behind the lens images the faces of the polygon onto the paper.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- After a mirror the light runs against z, so the thickness is negative.
- Refractive index and Abbe number are at the d line, as printed. The glasses are named in the text:
  PK-51A, LAK-21, SFL-56 and F-2 of Schott.

## System

- Object at infinity.
- Stop: 24 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 27 degrees.
- Wavelengths: 0.532, 0.4579 and 0.685 um. The main one is 0.532 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -33.0678 | 10.634 | 1.529/77.0 |  |
| 2 | sphere | -44.642 | 0.925 | air |  |
| 3 | sphere | -341.05 | 7.654 | 1.641/60.1 |  |
| 4 | sphere | -85.6131 | 0.836 | air |  |
| 5 | sphere | 423.736 | 12.55 | 1.785/26.1 |  |
| 6 | sphere | 129.48 | 6.034 | air |  |
| 7 | sphere | 139.081 | 19.689 | 1.620/36.4 |  |
| 8 | sphere | 403.727 | 153.053 | air |  |
| 9 | coordinate break |  | 0 |  | cylinder mirror, turned by 7 degrees |
| 10 | toroid | y: infinity, x: -190.5 | 0 | mirror | cylinder mirror |
| 11 | coordinate break |  | -162.96 |  | back to the light |
| 12 | sphere | infinity |  |  | image |

Materials are given as index and Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 9 | 0 | 0 | 0 | 7 | 0 | decenter first |
| 11 | 0 | 0 | 0 | 7 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 426.4 | mm | 2 | printed | text.md, paragraph 80 |
| h1 | height y of the light point on the paper (size) | field 9 deg, 532 nm | 50.12 | mm | 0.3 | printed | TABLE 1B, mean of both sides, in text.md |
| h2 | height y of the light point on the paper (size) | field 18 deg, 532 nm | 101.4 | mm | 0.5 | printed | TABLE 1B, mean of both sides, in text.md |
| h3 | height y of the light point on the paper (size) | field 27 deg, 532 nm | 154.93 | mm | 0.8 | printed | TABLE 1B, mean of both sides, in text.md |

## Printed but not compared

- The spot sizes of TABLE 2 and the cross scan shifts of TABLE 3: not compared.

## Notes

- The stop is the face of the polygon. The light goes straight on here, without the fold.
- The beam in front of the polygon converges along the scan line: it would meet 488.9 mm behind the
  rear focal point of the lens, about 1010 mm behind the polygon (text). For parallel light the
  focus would be 132 mm behind the paper. Across the line it has its waist on the polygon.
- Check with that beam, with the indices as printed: along the scan line the focus is 1.5 to 2.6 mm
  behind the paper, across it 0.3 to 0.9 mm behind the paper, and the heights are 50.17, 101.53 and
  155.18 mm.
- "IDEAL RAYHT" in the tables is 326.4 mm times the angle. That is the travel of the light point for
  each radian of the converging beam, not the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
