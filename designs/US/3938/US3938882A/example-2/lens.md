# Camera lens, 8 elements, 100 mm

- lens: US3938882A/example-2
- source: US3938882A
- example: Example 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High numerical aperture
intermediate wide angle objective". It has 8 elements with spherical surfaces only. The focal length
is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.525 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.4 | 6.9 | 1.53172 / 48.9 | element 1 |
| 2 | 73.563 | 9.42 | air |  |
| 3 | 128.468 | 3 | 1.54072 / 47.2 | element 2 |
| 4 | 56.023 | 10.95 | air |  |
| 5 | 168.28 | 15.37 | 1.834 / 37.2 | element 3 |
| 6 | -3453.988 | 8.27 | air |  |
| 7 | 71.325 | 23.82 | 1.79952 / 42.3 | element 4 |
| 8 | -246.25 | 9.05 | air |  |
| 9 | -195 | 6.25 | 1.72825 / 28.5 | element 5 |
| 10 | 58.013 | 10.25 | air |  |
| 11 | -176.7 | 3.75 | 1.69895 / 30.1 | element 6 |
| 12 | 70.078 | 18.85 | 1.7859 / 44.2 | element 7 |
| 13 | -79.025 | 0.25 | air |  |
| 14 | 996.25 | 18.8 | 1.6583 / 53.4 | element 8 |
| 15 | -155.585 | 92.61713 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |
| f_a | focal length of the first two lenses | surfaces 1 to 4 | -103.37 | mm | 0.4 | printed | Example 2 in text.md |
| f_b | focal length of the first four lenses | surfaces 1 to 8 | 76.42 | mm | 0.35 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the fourth and the fifth lens; its exact place in this space is
  not printed.
- Field: the text names an angle of view of 55 to 60 degrees for the lenses of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
