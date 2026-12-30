# Converter lens, 4 elements, -58.461 mm

- lens: US4768868A/example-2
- source: US4768868A
- example: Example 2 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -58.461
- magnification: 1.554
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.554 times longer. It has 4
elements with spherical surfaces only. The focal length is -58.461 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -24.596 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.954 | 0.9 | 1.78797 / 47.5 | element 1 |
| 2 | 32.07 | 2.4 | 1.59507 / 35.5 | element 2 |
| 3 | -11.833 | 0.1 | air |  |
| 4 | -17.677 | 0.9 | 1.90265 / 35.8 | element 3 |
| 5 | -278.925 | 1.5 | air |  |
| 6 | -8.754 | 0.9 | 1.77279 / 49.4 | element 4 |
| 7 | -12.416 | 31.44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -58.461 | mm | 0.234 | printed | Example 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.554 |  | 0.016 | printed | Example 2 in text.md |
| f_group_1 | focal length of surfaces 1 to 3 in air |  | 18.904 | mm | 0.151 | printed | Example 2 in text.md |
| f_group_2 | focal length of surfaces 4 to 5 in air |  | -20.943 | mm | 0.168 | printed | Example 2 in text.md |
| f_group_3 | focal length of surfaces 6 to 7 in air |  | -43.008 | mm | 0.344 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 24.596 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML1 (focal length 35, F/2.8), the lens of US4676607A,
  embodiment 4, made smaller from a focal length of 100.
- Behind that camera lens, at a distance of 1.454 from its last surface, the whole has a focal
  length of 54.4, F/4.35 and a field of 42.6 degrees (printed, not compared).
- The table was read by an AI from the text of the patent and traced before it was taken.
