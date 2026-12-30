# Wide-angle light guide lens for an endoscope, 2 elements, 2.252 mm

- lens: US4017150A/embodiment
- source: US4017150A
- example: Embodiment, FIG. 3, in text.md
- type: illumination, endoscope
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.252
- wavelength_um: 0.58756
- reading: AI

## Description

Two equal lenses in front of the light guide of an endoscope, by Olympus. The light of the glass
fibers crosses close behind the lens and then spreads over a field of 80 degrees or more, so that a
wide-angle endoscope sees an evenly lit picture. The table runs from the end of the light guide
outwards.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Field: object heights up to 1.5.
- Image plane: where light that leaves the light guide parallel to the axis comes together, the last
  thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.1 | 1.7859 / 44.2 | element 1 |
| 2 | -3.5 | 0.1 | air |  |
| 3 | 3.5 | 1.1 | 1.7859 / 44.2 | element 2 |
| 4 | infinity | 1.5855 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.252 | mm | 0.009 | printed | text.md, embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the end of the light guide, 3 mm wide, 0.2 mm in front of surface 1.
- A second embodiment has the same lens, moved by a small amount t across the light guide to light
  the field of an endoscope that looks past it. In claims t is 0.2 mm.
- The distance from the last surface to the focus is calculated, not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
