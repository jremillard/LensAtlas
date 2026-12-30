# Converter lens, 4 elements, -57.412 mm

- lens: US4768868A/example-9
- source: US4768868A
- example: Example 9 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -57.412
- magnification: 1.614
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.614 times longer. It has 4
elements with spherical surfaces only. The focal length is -57.412 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -25.328 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.231 | 2.9 | 1.54814 / 45.9 | element 1 |
| 2 | -14.851 | 0.6 | air |  |
| 3 | -18.297 | 1 | 1.84042 / 43.3 | element 2 |
| 4 | -106.425 | 1.1 | air |  |
| 5 | -14.196 | 1 | 1.86994 / 39.8 | element 3 |
| 6 | infinity | 2.3 | 1.71736 / 29.5 | element 4 |
| 7 | -22.135 | 32.422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -57.412 | mm | 0.23 | printed | Example 9 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.614 |  | 0.016 | printed | Example 9 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 22.98 | mm | 0.184 | printed | Example 9 in text.md |
| f_group_2 | focal length of surfaces 3 to 4 in air |  | -26.428 | mm | 0.211 | printed | Example 9 in text.md |
| f_group_3 | focal length of surfaces 5 to 7 in air |  | -39.758 | mm | 0.318 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 25.328 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML5 (focal length 39, F/3.5), which is in the folder
  master-lens-5.
- Behind that camera lens, at a distance of 4.7 from its last surface, the whole has a focal length
  of 63, F/5.65 and a field of 37.4 degrees (printed, not compared).
- The table was read by an AI from the text of the patent and traced before it was taken.
