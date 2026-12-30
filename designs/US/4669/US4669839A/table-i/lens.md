# Main lens of a surgical laser microscope

- lens: US4669839A/table-i
- source: US4669839A
- example: Table I, in text.md
- type: stereo microscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The main lens of a Zeiss instrument for treating a patient, mostly an eye, with an invisible laser
while looking at the place. The surgeon and the laser at 1064 nm look through the same lens. It
makes the light from the patient parallel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 119.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 486.97 | 7 | 1.6209 / 60.3 |  |
| 2 | -105.93 | 0.3 | air |  |
| 3 | 427.81 | 4 | 1.8052 / 25.4 |  |
| 4 | 78.298 | 0.3 | air |  |
| 5 | 79.719 | 7.7 | 1.5532 / 63.5 |  |
| 6 | -227.12 | 20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front_focus | distance of the object from surface 1 for which the light leaves parallel |  | 119.4 | mm | 0.5 | printed | Table I, s1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is a choice; the light is parallel there.
- Focal length: not printed; the table gives 124.7 mm.
- The lens is corrected for 1064 and 633 nm. For visible light a second element comes into the
  viewing path, see table-ii.
- The table was read by an AI from the text of the patent and traced before it was taken.
