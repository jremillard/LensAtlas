# Endoscope objective, 4 elements, 1 mm

- lens: US4037938A/embodiment-7
- source: US4037938A
- example: Embodiment 7 and claim 11, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for a fiber endoscope. A negative front lens that is also the cover glass
gives a wide view, and a positive group of a single lens and a cemented pair behind it sends the
light almost straight into the bundle of glass fibers, so that little is lost. A prism between the
two groups can turn the view to the side; it is drawn here as a straight block of glass. All lengths
are scaled to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28 | 1.51633 / 64.15 | element 1 |
| 2 | 1.04 | 0.37 | air |  |
| 3 | infinity | 3.33 | 1.8061 / 40.92 | prism |
| 4 | infinity | 0.79 | air |  |
| 5 | -60.625 | 0.46 | 1.6968 / 55.62 | element 2 |
| 6 | -2.543 | 0.09 | air |  |
| 7 | 2.964 | 0.74 | 1.62041 / 60.27 | element 3 |
| 8 | -1.419 | 0.23 | 1.84666 / 23.88 | element 4 |
| 9 | -3.043 | 2.225869 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.014 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f`: the focal length of 1 stands in the patent as part of a formula picture, which the text
  leaves out. All nine embodiments give 1 within 1.4 %.
- The table is printed twice, in the description and in the claims. All numbers agree, but d7 is
  labeled d6 in the description.
- Stop: the text says that it is in front of the rear group, preferably near its first surface. The
  distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
