# Converter lens, 4 elements, -37.625 mm

- lens: US4768868A/example-5
- source: US4768868A
- example: Example 5 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -37.625
- magnification: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 2 times longer. It has 4
elements with spherical surfaces only. The focal length is -37.625 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -24.062 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.46 | 2.5 | 1.54765 / 42.2 | element 1 |
| 2 | -12.391 | 0.1 | air |  |
| 3 | -19.307 | 0.9 | 1.90265 / 35.8 | element 2 |
| 4 | 13.129 | 2 | 1.7552 / 27.6 | element 3 |
| 5 | -306.261 | 1 | air |  |
| 6 | -8.863 | 0.9 | 1.7481 / 52.3 | element 4 |
| 7 | -14.949 | 37.751 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -37.625 | mm | 0.15 | printed | Example 5 in text.md |
| m | magnification, absolute value, object at the given distance |  | 2 |  | 0.02 | printed | Example 5 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 17.198 | mm | 0.138 | printed | Example 5 in text.md |
| f_group_2 | focal length of surfaces 3 to 5 in air |  | -18.003 | mm | 0.144 | printed | Example 5 in text.md |
| f_group_3 | focal length of surfaces 6 to 7 in air |  | -31.069 | mm | 0.249 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 24.062 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML2 (focal length 35, F/2.8), which is in the folder
  master-lens-2.
- Behind that camera lens, at a distance of 1.747 from its last surface, the whole has a focal
  length of 70, F/5.6 and a field of 33.4 degrees (printed, not compared).
- The table was read by an AI from the text of the patent and traced before it was taken.
