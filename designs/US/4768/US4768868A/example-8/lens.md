# Converter lens, 4 elements, -58.338 mm

- lens: US4768868A/example-8
- source: US4768868A
- example: Example 8 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -58.338
- magnification: 1.617
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.617 times longer. It has 4
elements with spherical surfaces only. The focal length is -58.338 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -27.384 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.201 | 2.8 | 1.57501 / 41.6 | element 1 |
| 2 | -13.67 | 0.64 | air |  |
| 3 | -13.936 | 1 | 1.86994 / 39.8 | element 2 |
| 4 | -799.71 | 0.65 | air |  |
| 5 | -24.785 | 0.9 | 1.84042 / 43.3 | element 3 |
| 6 | 92.38 | 2.1 | 1.69895 / 30.1 | element 4 |
| 7 | -35.649 | 35.446 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -58.338 | mm | 0.233 | printed | Example 8 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.617 |  | 0.016 | printed | Example 8 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 18.39 | mm | 0.147 | printed | Example 8 in text.md |
| f_group_2 | focal length of surfaces 3 to 4 in air |  | -16.313 | mm | 0.131 | printed | Example 8 in text.md |
| f_group_3 | focal length of surfaces 5 to 7 in air |  | -68.147 | mm | 0.545 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 27.384 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML4 (focal length 39, F/3.5), the lens of US4676607A,
  embodiment 5, made smaller from a focal length of 100.
- Behind that camera lens, at a distance of 2.75 from its last surface, the whole has a focal length
  of 63, F/5.66 and a field of 37 degrees (printed, not compared).
- The table was read by an AI from the text of the patent and traced before it was taken.
