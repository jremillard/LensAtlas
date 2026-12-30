# Converter lens, 4 elements, -38.837 mm

- lens: US4768868A/example-4
- source: US4768868A
- example: Example 4 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -38.837
- magnification: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 2 times longer. It has 4
elements with spherical surfaces only. The focal length is -38.837 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -23.799 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.771 | 2.5 | 1.54765 / 42.2 | element 1 |
| 2 | -12.687 | 0.1 | air |  |
| 3 | -32.756 | 0.9 | 1.84042 / 43.3 | element 2 |
| 4 | 140.871 | 1 | air |  |
| 5 | -10.017 | 0.9 | 1.88067 / 41.1 | element 3 |
| 6 | 40.882 | 2.3 | 1.6727 / 32.2 | element 4 |
| 7 | -21.631 | 37.789 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -38.837 | mm | 0.155 | printed | Example 4 in text.md |
| m | magnification, absolute value, object at the given distance |  | 2 |  | 0.02 | printed | Example 4 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 17.033 | mm | 0.136 | printed | Example 4 in text.md |
| f_group_2 | focal length of surfaces 3 to 4 in air |  | -31.548 | mm | 0.252 | printed | Example 4 in text.md |
| f_group_3 | focal length of surfaces 5 to 7 in air |  | -17.597 | mm | 0.141 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 23.799 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML2 (focal length 35, F/2.8), which is in the folder
  master-lens-2.
- The table was read by an AI from the text of the patent and traced before it was taken.
