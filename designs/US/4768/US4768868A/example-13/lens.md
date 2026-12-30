# Converter lens, 4 elements, -44 mm

- lens: US4768868A/example-13
- source: US4768868A
- example: Example 13 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -44
- magnification: 1.889
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.889 times longer. It has 4
elements with spherical surfaces only. The focal length is -44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -26.321 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.362 | 2.1 | 1.4645 / 65.79 | element 1 |
| 2 | -13.257 | 0.3 | air |  |
| 3 | -20.081 | 0.9 | 1.79668 / 45.42 | element 2 |
| 4 | 11.998 | 2.1 | 1.68893 / 31.15 | element 3 |
| 5 | -51.157 | 0.5 | air |  |
| 6 | -12.113 | 0.9 | 1.744 / 45.06 | element 4 |
| 7 | -30.82 | 40.252 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -44 | mm | 0.176 | printed | Example 13 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.889 |  | 0.019 | printed | Example 13 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 21.5 | mm | 0.172 | printed | Example 13 in text.md |
| f_group_2 | focal length of surfaces 3 to 5 in air |  | -29.2 | mm | 0.234 | printed | Example 13 in text.md |
| f_group_3 | focal length of surfaces 6 to 7 in air |  | -27.4 | mm | 0.219 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 26.321 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML7 (focal length 36, F/2.85), which is in the folder
  master-lens-7.
- The table was read by an AI from the text of the patent and traced before it was taken.
