# Converter lens, 4 elements, -48.972 mm

- lens: US4768868A/example-6
- source: US4768868A
- example: Example 6 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -48.972
- magnification: 1.87
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Nippon Kogaku K. K. (Nikon) from the patent "Rear conversion lens". It is
swung in behind the lens of a compact camera and makes its focal length 1.87 times longer. It has 4
elements with spherical surfaces only. The focal length is -48.972 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -27.619 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.973 | 2.8 | 1.53256 / 45.9 | element 1 |
| 2 | -13.928 | 0.4 | air |  |
| 3 | -16.928 | 1 | 1.84042 / 43.3 | element 2 |
| 4 | -75.977 | 1.6 | air |  |
| 5 | -15.355 | 0.8 | 1.883 / 41 | element 3 |
| 6 | 51.783 | 2.5 | 1.69895 / 30.1 | element 4 |
| 7 | -26.42 | 40.885 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -48.972 | mm | 0.196 | printed | Example 6 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.87 |  | 0.019 | printed | Example 6 in text.md |
| f_group_1 | focal length of surfaces 1 to 2 in air |  | 21.165 | mm | 0.169 | printed | Example 6 in text.md |
| f_group_3 | focal length of surfaces 5 to 7 in air |  | -31.58 | mm | 0.253 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: this lens stands behind a camera lens. Its object is the image of that lens, 27.619 behind
  surface 1, so the distance is negative.
- The patent uses it with its master lens ML3 (focal length 39, F/2.8), the lens of US4676607A,
  embodiment 1, made smaller from a focal length of 100.
- The focal length of surfaces 3 to 4 is printed as -21.118; the table gives -26.119. It is not
  compared.
- Behind that camera lens, at a distance of 1.3 from its last surface, the whole has a focal length
  of 73, F/5.24 and a field of 32.2 degrees (printed, not compared).
- The table was read by an AI from the text of the patent and traced before it was taken.
