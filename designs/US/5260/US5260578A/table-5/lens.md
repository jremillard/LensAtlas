# Scanning eyepiece (8x) with adapter lens for a confocal microscope, UV and visible

- lens: US5260578A/table-5
- source: US5260578A
- example: Table 5, in text.md
- type: microscope scan lens
- elements: 9
- surfaces: sphere
- materials: fused silica and calcium fluoride
- configurations: 1
- object: infinity
- wavelength_um: 0.494
- reading: AI

## Description

A scanning eyepiece for a confocal laser microscope that also works in the ultraviolet, by the Mayo
Foundation. A mirror moves the laser beam. The eyepiece focuses the parallel beam in the plane where
the objective makes its picture. All lenses are of fused silica and calcium fluoride. Here an
adapter lens follows that makes the beam parallel again for the objective of an inverted microscope.
The two together also make an image of the scanning mirror near the objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The glasses are fused silica and calcium fluoride at 494 nm: index 1.46266 and 1.43671.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.201 | air | scanning mirror |
| 2 | -64.724 | 7 | silica |  |
| 3 | -56.024 | 0 | air |  |
| 4 | 18.63 | 10 | CaF2 |  |
| 5 | -22.758 | 0.44 | air |  |
| 6 | -20.66 | 2 | silica |  |
| 7 | 20.517 | 1 | air |  |
| 8 | 39.746 | 9.54 | CaF2 |  |
| 9 | -33.82 | 0 | air |  |
| 10 | 26.229 | 9.54 | CaF2 |  |
| 11 | -72.437 | 1.7 | air |  |
| 12 | -22.471 | 2 | silica |  |
| 13 | -103.178 | 12.021 | air |  |
| 14 | infinity | 148.896 | air | focus of the eyepiece |
| 15 | 405.219 | 3 | silica |  |
| 16 | 53.314 | 0.063 | air |  |
| 17 | 55.55 | 7 | CaF2 |  |
| 18 | -82.494 | 0 | air |  |
| 19 | 1672.767 | 4 | silica |  |
| 20 | -805.477 | 151.452 | air |  |

Materials: silica has the index 1.46266 and CaF2 1.43671 at 494 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil | distance of the image of surface 1 behind surface 20 |  | 151.452 | mm | 2 | printed | Table 5 in text.md |
| visual | visual magnification of the eyepiece, 250 mm divided by the focal length of surfaces 2 to 13 |  | 8 |  | 0.5 | printed | title of Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 is the place of the scanning mirror, surface 14 the focus of the eyepiece. The last
  thickness goes to surface 21 of the patent, a plane near the back of the objective, where the
  image of the scanning mirror lies.
- Index: the patent only names the materials. The indices of fused silica and calcium fluoride are
  calculated with the formulas of Malitson for 494 nm, the reference wavelength of the patent's
  tables 7 and 8.
- Aperture: the patent gives only a "minimum aperture" of 12 mm for the first eyepieces. The width
  of the laser beam is not said.
- The table was read by an AI from the text of the patent and traced before it was taken.
