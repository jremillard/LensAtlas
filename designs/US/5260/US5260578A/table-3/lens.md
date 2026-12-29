# Scanning eyepiece 38.8 mm for a confocal microscope, UV and visible

- lens: US5260578A/table-3
- source: US5260578A
- example: Table 3, in text.md
- type: microscope scan lens
- elements: 6
- surfaces: sphere
- materials: fused silica and calcium fluoride
- configurations: 1
- object: infinity
- focal_length_mm: 38.82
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
- Stop: 32 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.609 | 7 | silica |  |
| 2 | -41.788 | 0 | air |  |
| 3 | 23.266 | 9.54 | CaF2 |  |
| 4 | -23.266 | 0 | air |  |
| 5 | -28.449 | 2 | silica |  |
| 6 | 19.287 | 1 | air |  |
| 7 | 23.266 | 9.54 | CaF2 |  |
| 8 | -23.266 | 1.5 | air |  |
| 9 | -16.113 | 1.5 | silica |  |
| 10 | 22.175 | 0 | air |  |
| 11 | 23.266 | 9.54 | CaF2 |  |
| 12 | -23.266 | 18.23727 | air |  |

Materials: silica has the index 1.46266 and CaF2 1.43671 at 494 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.82 | mm | 0.155 | printed | Table 3 in text.md |
| bf | back focus, distance behind the last surface |  | 18.24 | mm | 0.073 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the scanning mirror stands 32 mm in front of surface 1, and all beams turn there.
- The printed front focus of 22.75 mm does not follow, 23.14 mm is calculated. Focal length and back
  focus fit.
- Index: the patent only names the materials. The indices of fused silica and calcium fluoride are
  calculated with the formulas of Malitson for 494 nm, the reference wavelength of the patent's
  tables 7 and 8.
- Aperture: the patent gives only a "minimum aperture" of 12 mm for the first eyepieces. The width
  of the laser beam is not said.
- The table was read by an AI from the text of the patent and traced before it was taken.
