# Converter lens, 4 elements, -70.459 mm

- lens: US4768868A/example-10
- source: US4768868A
- example: Example 10 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -70.459
- magnification: 1.634
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.634 times longer. It has 4
elements with spherical surfaces only. The focal length is -70.459 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -31.934 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.03 | 3.5 | 1.54814 / 45.9 | element 1 |
| 2 | -17.417 | 0.75 | air |  |
| 3 | -20.705 | 1.2 | 1.84042 / 43.3 | element 2 |
| 4 | -88.185 | 1.43 | air |  |
| 5 | -18.34 | 1 | 1.84042 / 43.3 | element 3 |
| 6 | infinity | 2.6 | 1.68893 / 31.1 | element 4 |
| 7 | -29.039 | 41.785 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -70.459 | mm | 0.282 | printed | Example 10 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.634 |  | 0.016 | printed | Example 10 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 28.526 | mm | 0.228 | printed | Example 10 in text.md |
| f_group_2 | focal length of surfaces 3 to 4 in air |  | -32.459 | mm | 0.26 | printed | Example 10 in text.md |
| f_group_3 | focal length of surfaces 5 to 7 in air |  | -50.413 | mm | 0.403 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 31.934 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML6 (focal length 46.5, F/2.8), which is in the folder
  master-lens-6.
- Behind that camera lens, at a distance of 6 from its last surface, the whole has a focal length of
  76, F/4.58 and a field of 31.6 degrees (printed, not compared).
- The table was read by an AI from the text of the patent and traced before it was taken.
