# Scanning eyepiece 40 mm (6.25x) for a confocal microscope, UV and visible

- lens: US5260578A/table-4
- source: US5260578A
- example: Table 4, in text.md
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
| 1 | infinity | 23.805 | air | scanning mirror, stop |
| 2 | -527.977 | 4 | silica |  |
| 3 | 35.895 | 0 | air |  |
| 4 | 23.49 | 10.5 | CaF2 |  |
| 5 | -17.021 | 0 | air |  |
| 6 | -18.51 | 2 | silica |  |
| 7 | 26.4 | 0 | air |  |
| 8 | 22.449 | 9.54 | CaF2 |  |
| 9 | -50.869 | 0 | air |  |
| 10 | 46.32 | 9.54 | CaF2 |  |
| 11 | -27.035 | 1.5 | air |  |
| 12 | -17.279 | 3 | silica |  |
| 13 | -39.099 | 26.52651 | air |  |

Materials: silica has the index 1.46266 and CaF2 1.43671 at 494 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| visual | visual magnification, 250 mm divided by the focal length |  | 6.25 |  | 0.05 | printed | title of Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has 25.615 mm behind surface 13 to the plane where the eyepiece focuses. The paraxial
  focus at 494 nm lies 0.9 mm behind that plane.
- Index: the patent only names the materials. The indices of fused silica and calcium fluoride are
  calculated with the formulas of Malitson for 494 nm, the reference wavelength of the patent's
  tables 7 and 8.
- Aperture: the patent gives only a "minimum aperture" of 12 mm for the first eyepieces. The width
  of the laser beam is not said.
- The table was read by an AI from the text of the patent and traced before it was taken.
