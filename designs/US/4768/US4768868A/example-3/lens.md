# Converter lens, 4 elements, -58.836 mm

- lens: US4768868A/example-3
- source: US4768868A
- example: Example 3 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -58.836
- magnification: 1.554
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.554 times longer. It has 4
elements with spherical surfaces only. The focal length is -58.836 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -24.269 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.281 | 2.1 | 1.59507 / 35.5 | element 1 |
| 2 | -12.7 | 0.1 | air |  |
| 3 | -16.817 | 0.9 | 1.86994 / 39.8 | element 2 |
| 4 | 35.36 | 1.4 | 1.62004 / 36.3 | element 3 |
| 5 | -246.404 | 1.5 | air |  |
| 6 | -9.359 | 1.2 | 1.90265 / 35.8 | element 4 |
| 7 | -12.467 | 30.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -58.836 | mm | 0.235 | printed | Example 3 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.554 |  | 0.016 | printed | Example 3 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 17.441 | mm | 0.14 | printed | Example 3 in text.md |
| f_group_2 | focal length of surfaces 3 to 5 in air |  | -17.773 | mm | 0.142 | printed | Example 3 in text.md |
| f_group_3 | focal length of surfaces 6 to 7 in air |  | -50.914 | mm | 0.407 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 24.269 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML1 (focal length 35, F/2.8), the lens of US4676607A,
  embodiment 4, made smaller from a focal length of 100.
- Behind that camera lens, at a distance of 1.782 from its last surface, the whole has a focal
  length of 54.4, F/4.35 and a field of 42.6 degrees (printed, not compared).
- The table was read by an AI from the text of the patent and traced before it was taken.
