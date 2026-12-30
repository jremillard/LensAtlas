# Converter lens, 4 elements, -60.558 mm

- lens: US4768868A/example-7
- source: US4768868A
- example: Example 7 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -60.558
- magnification: 1.616
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.616 times longer. It has 4
elements with spherical surfaces only. The focal length is -60.558 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -27.834 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.453 | 2.8 | 1.58144 / 40.8 | element 1 |
| 2 | -13.65 | 0.63 | air |  |
| 3 | -14.01 | 1 | 1.86994 / 39.8 | element 2 |
| 4 | -143.863 | 0.6 | air |  |
| 5 | -23.128 | 1 | 1.86994 / 39.8 | element 3 |
| 6 | 116.966 | 2 | 1.72825 / 28.3 | element 4 |
| 7 | -35.739 | 36.538 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -60.558 | mm | 0.242 | printed | Example 7 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.616 |  | 0.016 | printed | Example 7 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 18.923 | mm | 0.151 | printed | Example 7 in text.md |
| f_group_2 | focal length of surfaces 3 to 4 in air |  | -17.906 | mm | 0.143 | printed | Example 7 in text.md |
| f_group_3 | focal length of surfaces 5 to 7 in air |  | -58.319 | mm | 0.467 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 27.834 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML4 (focal length 39, F/3.5), the lens of US4676607A,
  embodiment 5, made smaller from a focal length of 100.
- The table was read by an AI from the text of the patent and traced before it was taken.
