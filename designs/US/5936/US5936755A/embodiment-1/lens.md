# Two-lens beam unit without focus that switches a laser printer from 600 to 300 dots per inch

- lens: US5936755A/embodiment-1
- source: US5936755A
- example: construction data of the first embodiment, text.md
- type: beam expander, laser printer
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: infinity
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.78
- reading: AI

## Description

A plano-convex and a plano-concave lens by Minolta that slide into the beam of a laser printer
behind the collimator. The pair makes the beam half as wide and the angle between two beams twice as
large. So the spots and the spacing of the lines on the drum double, and the printer switches from
600 to 300 dots per inch.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: none. The light leaves parallel, as it came in.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.3416 | 4 | 1.51118 | element 1 |
| 2 | infinity | 55.37 | air |  |
| 3 | infinity | 3 | 1.51118 | element 2 |
| 4 | 30.6708 | 0 | air | to the cylinder lens |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | angular magnification | parallel light in and out | 2 |  | 0.01 | printed | beam diameter twice as large on the drum, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Parallel light stays parallel: the first lens has a focal length of 120 mm, the second one of -60
  mm, and their focal points meet within 0.02 mm. The last thickness is written as 0.
- Other parts are given by their focal length only: collimator 15, cylinder lens 200, scanning lens
  270 along and 110 across the scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.
