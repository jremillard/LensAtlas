# Converter lens, 4 elements, -76.687 mm

- lens: US4743101A/example-3
- source: US4743101A
- example: Example 3 in text.md
- type: converter lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -76.687
- magnification: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear-attachment lens
system". It has 4 elements and 1 aspheric surface. The focal length is -76.687 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -35.8 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.052 | 1.4 | 1.883 / 40.8 | element 1 |
| 2 | 15.547 | 8.23 | 1.5927 / 35.3 | element 2 |
| 3 | -42.027 | 3.16 | air |  |
| 4 | -32.767 | 2.2 | 1.7725 / 49.7 | element 3 |
| 5 | 40.292 | 0.2 | air |  |
| 6 | 39.491 | 6.57 | 1.4645 / 65.9 | element 4 |
| 7 | -61.331 | 37.78033 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.07E-05 | -2.95E-08 | 4.45E-11 | -6.33E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -76.687 | mm | 0.307 | printed | Example 3 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.6 |  | 0.016 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 4 is -32.767, the patent
  text has -35.767. With this number the printed focal length and the printed magnification of 1.600
  follow.
- Object: this lens stands behind a master lens. Its object is the image of the master lens, 35.8
  behind surface 1, so the distance is negative.
- Aperture: the patent prints an effective F-number of 1.7 for the master lens. With this lens
  behind it, it is 1.6 times larger.
- The table was read by an AI from the text of the patent and traced before it was taken.
