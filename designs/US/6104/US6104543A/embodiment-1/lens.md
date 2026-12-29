# Eyepiece, 4 elements, 10.68 mm

- lens: US6104543A/embodiment-1
- source: US6104543A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.68
- f_number: not given
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece optical system". It has
4 elements and 2 aspheric surfaces. The focal length is 10.68 mm, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.552 | 1 | 1.78472 / 25.7 | element 1 |
| 2 | 10.021 | 5.9 | 1.58913 / 61.2 | element 2 |
| 3 | -11.576 | 0.5 | air |  |
| 4 | 8.291 | 3 | 1.49176 / 57.4 | element 3, asphere |
| 5 | 9.687 | 9.62 | air |  |
| 6 | 9.793 | 3.2 | 1.49176 / 57.4 | element 4, asphere |
| 7 | 7.272 | -3.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.701E-04 | 2.509E-06 | -6.733E-08 |
| 6 | 0 | 8.816E-04 | -3.555E-05 | 7.165E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.68 | mm | 0.0427 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | -3.01 | mm | 0.012 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06104543-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated -2.89987). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
