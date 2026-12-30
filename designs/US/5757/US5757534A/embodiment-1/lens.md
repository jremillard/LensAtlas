# Laser scanning lens with a cylinder mirror, 100 mm

- lens: US5757534A/embodiment-1
- source: US5757534A
- example: Embodiment 1, Table 1, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, toroid or cylinder, mirror, tilted
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 32
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji, followed by a cylinder mirror that folds the light and
a weak negative cylinder lens near the drum, which also serves as the dust window. Mirror and window
only work across the scan line: they image the facet of the turning mirror onto the drum. The table
runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm, the wavelength of the laser.
- After the mirror the light runs against z. So thicknesses and the radii of the lenses behind the
  mirror have the other sign than in the patent, and so do their aspheric terms.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about y. A positive tilt about y turns the z axis towards +x. Its thickness follows the new z
  axis.

## System

- Object at infinity.
- Stop: 10.115 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 32 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -204.45 | 4.996 | 1.71222 |  |
| 2 | sphere | 317.885 | 11.65 | air |  |
| 3 | sphere | 1098.885 | 7.15 | 1.71222 |  |
| 4 | sphere | -51.977 | 58.554 | air |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | toroid | y: infinity, x: -60.016 | 0 | mirror |  |
| 7 | coordinate break |  | -15.385 |  |  |
| 8 | toroid | y: infinity, x: 39.604 | -1.923 | 1.51118 |  |
| 9 | sphere | infinity | -34.615 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 15 | 0 | decenter first |
| 7 | 0 | 0 | 0 | 15 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.4 | printed | data of Embodiment 1, Table 1, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 34.615 | mm | 0.15 | printed | Table 1, text.md |
| tilt | distance from the last surface to the drum, taken as the paraxial image of the turning mirror across the scan line |  | 34.615 | mm | 0.3 | printed | Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The mirror is tilted by 15 degrees, as printed; the tilt makes its power across the scan line
  larger by 1/cos 15°, and only then the focus lies on the drum.
- Traced through the whole system up to 32 degrees on both sides (spot at 55.8 mm): along the scan
  line the focus stays within 0.1 mm of the drum. Across it the focus lies between -0.6 and +0.1 mm
  from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.80 and 0.87. The scan line is straight to
  0.00 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
