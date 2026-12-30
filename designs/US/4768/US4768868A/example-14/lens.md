# Converter lens, 4 elements, -42.372 mm

- lens: US4768868A/example-14
- source: US4768868A
- example: Example 14 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -42.372
- magnification: 1.889
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.889 times longer. It has 4
elements with spherical surfaces only. The focal length is -42.372 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -25.412 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.83 | 2.3 | 1.49108 / 57.57 | element 1 |
| 2 | -13.524 | 0.25 | air |  |
| 3 | -19.219 | 0.9 | 1.78797 / 47.53 | element 2 |
| 4 | 14.754 | 2.2 | 1.64831 / 33.77 | element 3 |
| 5 | -44.315 | 0.5 | air |  |
| 6 | -12.596 | 0.9 | 1.78797 / 47.53 | element 4 |
| 7 | -32.462 | 38.26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -42.372 | mm | 0.169 | printed | Example 14 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.889 |  | 0.019 | printed | Example 14 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 21.1 | mm | 0.169 | printed | Example 14 in text.md |
| f_group_2 | focal length of surfaces 3 to 5 in air |  | -28.785 | mm | 0.23 | printed | Example 14 in text.md |
| f_group_3 | focal length of surfaces 6 to 7 in air |  | -26.655 | mm | 0.213 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 25.412 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML7 (focal length 36, F/2.85), which is in the folder
  master-lens-7.
- The table was read by an AI from the text of the patent and traced before it was taken.
