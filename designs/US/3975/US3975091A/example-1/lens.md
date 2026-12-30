# Camera lens, 7 elements, 100 mm

- lens: US3975091A/example-1
- source: US3975091A
- example: Example 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle photographic lens".
It has 7 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.85 | 14.46 | 1.69895 / 30.1 | element 1 |
| 2 | 241.7 | 0.35 | air |  |
| 3 | 101.75 | 7.12 | 1.64 / 60.2 | element 2 |
| 4 | 42.44 | 16.7 | air |  |
| 5 | 75.03 | 7.12 | 1.51633 / 64.1 | element 3 |
| 6 | 41.73 | 30.95 | air |  |
| 7 | 107.63 | 18.91 | 1.734 / 51.5 | element 4 |
| 8 | -108.57 | 9.47 | air |  |
| 9 | -171.54 | 17.15 | 1.80518 / 25.4 | element 5 |
| 10 | 118.06 | 9.62 | air |  |
| 11 | -146.41 | 10.56 | 1.60311 / 60.7 | element 6 |
| 12 | -56.83 | 3.51 | air |  |
| 13 | 393.39 | 12.84 | 1.60311 / 60.7 | element 7 |
| 14 | -149.49 | 133.57 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 133.57 | mm | 0.6 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the radius of surface 1 is printed as 128.85 and taken as 125.85; the radius
  of surface 8 has lost its minus sign in the description, the claim prints it. The printed focal
  lengths of the first element (357.1), of the first three (-96.47) and of the first four (132.8)
  and the printed image distance then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
