# Objective of night vision goggles, folded, 21.7 mm F/1.2

- lens: US4655562A/objective
- source: US4655562A
- example: Components 206 to 218, in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.7
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

The objective that forms the picture on the image intensifier of night vision goggles. A weak
negative pair in front, a long space for a mirror, a strong positive group and a field flattener
close to the intensifier. A mirror in the 24 mm space folds the path; the file keeps it straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number as printed (three decimals).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number: 1.2 is printed, but use F/1.7, see the notes.
- Field: image heights up to 9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.17 | 2.3 | 1.834 / 37.3 |  |
| 2 | 197.813 | 0.1 | air |  |
| 3 | 15.74 | 1.2 | 1.834 / 37.3 |  |
| 4 | 9.3848 | 24 | air |  |
| 5 | -32.968 | 3.1 | 1.713 / 53.8 |  |
| 6 | -15.74 | 0.1 | air |  |
| 7 | 187.89 | 4.2 | 1.487 / 70.4 |  |
| 8 | -15.473 | 1.2 | 1.847 / 23.8 |  |
| 9 | -41.483 | 0.1 | air |  |
| 10 | 41.923 | 2.7 | 1.620 / 60.3 |  |
| 11 | -65.345 | 22 | air |  |
| 12 | -19.6 | 1.2 | 1.806 / 40.7 |  |
| 13 | -458.847 | 0.2827 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.7 | mm | 0.11 | printed | claim 17 |
| bf | image distance |  | 0.2827 | mm | 0.12 | printed | air space to the intensifier |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints F/1.2 (T/1.65). With the printed numbers the axis beam passes to about F/1.5;
  further out it is totally reflected in component 210. Down to F/1.7 the lens is sharp to one wave
  on the axis.
- The text gives the radii with the sign of the power of the surface, not of the curve: the radius
  of a rear surface changes its sign here.
- The text prints 3.1 mm as the thickness of component 212, the claims 4.200 twice. With 4.2 the
  image distance fits better (0.38 instead of 0.57, printed 0.28), so 4.2 is used.
- The image height is half of the 18 mm of the intensifier.
- The lens works in visible and near infrared light. The indexes are those of the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
