# Wide-angle lens, 7 elements, 100 mm

- lens: US4018511A/example
- source: US4018511A
- example: EXAMPLE in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographic wide angle
lens". It has 7 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.15 | 6.15 | 1.60738 / 56.8 | element 1 |
| 2 | 72.55 | 19.93 | air |  |
| 3 | 186.64 | 10.5 | 1.713 / 53.9 | element 2 |
| 4 | -402.24 | 0.59 | air |  |
| 5 | 1834.76 | 6.41 | 1.56873 / 63.1 | element 3 |
| 6 | 49.54 | 14.12 | air |  |
| 7 | 65.07 | 30.23 | 1.79952 / 42.2 | element 4 |
| 8 | -362.02 | 18.91 | air |  |
| 9 | -69.86 | 7.23 | 1.80518 / 25.4 | element 5 |
| 10 | 152 | 6.69 | air |  |
| 11 | -235.1 | 11.4 | 1.734 / 51.5 | element 6 |
| 12 | -60.16 | 2 | air |  |
| 13 | 381.07 | 12.45 | 1.64 / 60.2 | element 7 |
| 14 | -105.28 | 115.4233 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d8 = 10.91, in the table and in the claim, and the focal length is then 97.05.
  With 18.91, one digit different, it is 100.00. The printed focal lengths of lenses 1 to 2, 1 to 3
  and 1 to 4 (653.59, -96.15, 141.84) follow from the table, so the misprint is behind lens 4, and
  the printed Petzval sum (0.198) follows from the radii and indices, so it is a distance. Read as
  18.91.
- The table was read by an AI from the text of the patent and traced before it was taken.
