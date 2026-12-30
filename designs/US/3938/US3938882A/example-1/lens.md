# Camera lens, 8 elements, 100 mm

- lens: US3938882A/example-1
- source: US3938882A
- example: Example 1 in text.md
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
- Stop: 4.635 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.5 | 3.95 | 1.51633 / 64.1 | element 1 |
| 2 | 57.275 | 9.52 | air |  |
| 3 | 132.25 | 5.32 | 1.6935 / 53.3 | element 2 |
| 4 | 55.875 | 9.42 | air |  |
| 5 | 167.5 | 7.5 | 1.834 / 37.2 | element 3 |
| 6 | 1537.5 | 2.5 | air |  |
| 7 | 69.06 | 26.5 | 1.7859 / 44.2 | element 4 |
| 8 | -178.523 | 9.27 | air |  |
| 9 | -149.5 | 9 | 1.76182 / 26.6 | element 5 |
| 10 | 68.25 | 9.67 | air |  |
| 11 | -159.375 | 5 | 1.74077 / 27.8 | element 6 |
| 12 | 80.75 | 19.2 | 1.8061 / 40.8 | element 7 |
| 13 | -79.5 | 3.75 | air |  |
| 14 | -951.448 | 8.75 | 1.7859 / 44.2 | element 8 |
| 15 | -111.275 | 96.51888 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| f_a | focal length of the first two lenses | surfaces 1 to 4 | -95.13 | mm | 0.4 | printed | Example 1 in text.md |
| f_b | focal length of the first four lenses | surfaces 1 to 8 | 83.54 | mm | 0.35 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the fourth and the fifth lens; its exact place in this space is
  not printed.
- Field: the text names an angle of view of 55 to 60 degrees for the lenses of the patent.
- Radius r7 is printed as 68.313. With it the focal length is 99.37 and that of the first four
  lenses 82.63 mm. The aberration table of the patent (Petzval term 0.637 of surface 7) gives a
  radius of 69.08. With 69.06 the two focal lengths are 100.0 and 83.55 mm, printed 100.0 and 83.54.
- The table was read by an AI from the text of the patent and traced before it was taken.
