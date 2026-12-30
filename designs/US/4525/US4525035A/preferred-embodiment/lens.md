# Wide-angle eyepiece for telescopes, 40 mm

- lens: US4525035A/preferred-embodiment
- source: US4525035A
- example: Preferred embodiment, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece of six lenses in four groups with a very wide field, by Albert Nagler. It is made for
fast telescopes. A weak negative doublet stands at each end and two strong single lenses between
them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -98.3 | 3.55 | 1.717/29.5 |  |
| 2 | 68.76 | 10.22 | 1.62/60.3 |  |
| 3 | -123.86 | 0.3 | air |  |
| 4 | 234.8 | 10.22 | 1.62/60.3 |  |
| 5 | -82.86 | 0.3 | air |  |
| 6 | 76.48 | 15.32 | 1.62/60.3 |  |
| 7 | -111.24 | 0.3 | air |  |
| 8 | 60.13 | 21.21 | 1.62/60.3 |  |
| 9 | -54.27 | 4.42 | 1.717/29.5 |  |
| 10 | 66.2 | 17.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.25 | printed | Preferred embodiment, in text.md |
| bf | paraxial image behind the last surface |  | 17.5 | mm | 0.25 | printed | Preferred embodiment, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the image of the telescope.
- The table gives a focal length of 39.81 mm and an image distance of 17.27 mm. The patent prints
  the round numbers 40 and 17.5 mm. With the exact index of the glass SF1, 1.71736, the focal length
  is 39.83 mm.
- The text says the eyepiece works best over 65 to 70 degrees and may be useful up to 80 degrees.
  The half field here is half of 65 degrees.
- The eye distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
