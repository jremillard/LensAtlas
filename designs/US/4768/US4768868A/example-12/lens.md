# Converter lens, 4 elements, -42.968 mm

- lens: US4768868A/example-12
- source: US4768868A
- example: Example 12 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -42.968
- magnification: 1.889
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.889 times longer. It has 4
elements with spherical surfaces only. The focal length is -42.968 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -25.221 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.666 | 2.3 | 1.53172 / 49.12 | element 1 |
| 2 | -13.542 | 0.25 | air |  |
| 3 | -19.878 | 0.9 | 1.86994 / 39.78 | element 2 |
| 4 | 21.741 | 2.2 | 1.72825 / 28.34 | element 3 |
| 5 | -39.429 | 0.5 | air |  |
| 6 | -12.366 | 0.9 | 1.84042 / 43.3 | element 4 |
| 7 | -31.58 | 38.524 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -42.968 | mm | 0.172 | printed | Example 12 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.889 |  | 0.019 | printed | Example 12 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 21.22 | mm | 0.17 | printed | Example 12 in text.md |
| f_group_2 | focal length of surfaces 3 to 5 in air |  | -32.923 | mm | 0.263 | printed | Example 12 in text.md |
| f_group_3 | focal length of surfaces 6 to 7 in air |  | -24.711 | mm | 0.198 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 25.221 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML7 (focal length 36, F/2.85), which is in the folder
  master-lens-7.
- The object distance d0 is printed as -25.412, the number of example 14; with it the magnification
  would be 1.905 and the image 39.21 behind the lens. With -25.221 the printed magnification 1.889
  and the printed image distance 38.524 both follow, so that is used. It also follows from the
  printed distance of 2.631 between the two lenses: 26.852 + 1 - 2.631 = 25.221.
- The table was read by an AI from the text of the patent and traced before it was taken.
