# Converter lens, 4 elements, -96.736 mm

- lens: US4743101A/example-1
- source: US4743101A
- example: Example 1, in text.md
- type: converter lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -96.736
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: 1.414

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear-attachment lens
system". It has 4 elements and one aspheric surface. The focal length is -96.736 mm, at a
magnification of 1.414.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -35.8 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.36 | 1.2 | 1.883 / 40.8 | element 1 |
| 2 | 17.179 | 7.95 | 1.5927 / 35.3 | element 2 |
| 3 | -40.022 | 2.38 | air |  |
| 4 | -33.043 | 1.2 | 1.83481 / 42.7 | element 3 |
| 5 | -5576.824 | 0.1 | air |  |
| 6 | 97.463 | 2.82 | 1.48749 / 70.1 | element 4 |
| 7 | -1375.429 | 36.998347 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.54E-05 | -1.08E-08 | -6.12E-13 | -2.42E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -96.736 | mm | 0.387 | printed | lens table of Example 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.414 |  | 0.0141 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object: this lens stands behind a master lens. Its object is the image of the master lens, 35.8
  behind surface 1, so the distance is negative.
- Aperture: the patent prints an effective F-number of 1.7 for the master lens. With this lens
  behind it, it is 1.414 times larger.
