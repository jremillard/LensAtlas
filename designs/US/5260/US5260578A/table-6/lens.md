# Scanning eyepiece 32 mm (8x) for a confocal microscope, UV and visible

- lens: US5260578A/table-6
- source: US5260578A
- example: Table 6, in text.md
- type: microscope scan lens
- elements: 6
- surfaces: sphere
- materials: fused silica and calcium fluoride
- configurations: 1
- object: infinity
- wavelength_um: 0.494
- reading: AI

## Description

A scanning eyepiece for a confocal laser microscope that also works in the ultraviolet, by the Mayo
Foundation. A mirror moves the laser beam. The eyepiece focuses the parallel beam in the plane where
the objective makes its picture. All lenses are of fused silica and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The glasses are fused silica and calcium fluoride at 494 nm: index 1.46266 and 1.43671.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 27.29 | air | scanning mirror, stop |
| 2 | -69.162 | 7 | silica |  |
| 3 | -64.215 | 0 | air |  |
| 4 | 18.63 | 10 | CaF2 |  |
| 5 | -22.758 | 0.6 | air |  |
| 6 | -19.983 | 2 | silica |  |
| 7 | 21.556 | 1 | air |  |
| 8 | 39.746 | 9.54 | CaF2 |  |
| 9 | -33.82 | 0 | air |  |
| 10 | 26.229 | 9.54 | CaF2 |  |
| 11 | -72.437 | 1.7 | air |  |
| 12 | -21.655 | 2 | silica |  |
| 13 | -78.532 | 12.19238 | air |  |

Materials: silica has the index 1.46266 and CaF2 1.43671 at 494 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| visual | visual magnification, 250 mm divided by the focal length |  | 8 |  | 0.5 | printed | title of Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has 12.18 mm behind surface 13 to the plane where the eyepiece focuses, the same as the
  paraxial focus here within 0.1 mm.
- The focal length of 32.46 mm gives 7.7x, the patent has the round value 8x.
- Index: the patent only names the materials. The indices of fused silica and calcium fluoride are
  calculated with the formulas of Malitson for 494 nm, the reference wavelength of the patent's
  tables 7 and 8.
- Aperture: the patent gives only a "minimum aperture" of 12 mm for the first eyepieces. The width
  of the laser beam is not said.
- The table was read by an AI from the text of the patent and traced before it was taken.
