# Converter lens, 4 elements, -42.458 mm

- lens: US4768868A/example-15
- source: US4768868A
- example: Example 15 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -42.458
- magnification: 1.889
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.889 times longer. It has 4
elements with spherical surfaces only. The focal length is -42.458 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -25.508 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.271 | 2.3 | 1.49108 / 57.57 | element 1 |
| 2 | -13.678 | 0.2 | air |  |
| 3 | -19.23 | 0.9 | 1.78797 / 47.53 | element 2 |
| 4 | 22.552 | 0.3 | air |  |
| 5 | 24.687 | 2.2 | 1.58518 / 30.24 | element 3 |
| 6 | -38.361 | 0.5 | air |  |
| 7 | -12.782 | 0.9 | 1.78797 / 47.53 | element 4 |
| 8 | -34.04 | 38.099 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -42.458 | mm | 0.17 | printed | Example 15 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.889 |  | 0.019 | printed | Example 15 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 20.537 | mm | 0.164 | printed | Example 15 in text.md |
| f_group_2 | focal length of surfaces 3 to 6 in air |  | -28.67 | mm | 0.229 | printed | Example 15 in text.md |
| f_group_3 | focal length of surfaces 7 to 8 in air |  | -26.47 | mm | 0.212 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 25.508 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML7 (focal length 36, F/2.85), which is in the folder
  master-lens-7.
- The table was read by an AI from the text of the patent and traced before it was taken.
