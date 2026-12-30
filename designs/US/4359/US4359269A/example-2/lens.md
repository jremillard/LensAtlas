# Zoom copying lens, F/5.7, 244.5 to 255.1 mm

- lens: US4359269A/example-2
- source: US4359269A
- example: Example 2, in text.md
- type: copying lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine that prints at natural size, reduced to 0.67 and enlarged to 1.41
without a change of the distance from original to copy. Three groups; the lens moves as a whole
while the two spaces change.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 14.92 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 150.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d14 | d18 |
|---|---|---|---|---|
| 1 | 450.463 | 3 | 3 | 450.463 |
| 2 | 538.075 | 15.939 | 15.939 | 336.974 |
| 3 | 353.486 | 12.646 | 12.646 | 528.15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.058 | 4 | 1.58913 / 61.0 |  |
| 2 | 53.925 | 5.09 | air |  |
| 3 | 54.457 | 8 | 1.56883 / 56.3 |  |
| 4 | 84.252 | d4 | air |  |
| 5 | 52.141 | 9.5 | 1.69680 / 55.5 |  |
| 6 | 102.23 | 8.13 | 1.60342 / 38.0 |  |
| 7 | 40.624 | 5 | air |  |
| 8 | 69.007 | 4.5 | 1.65160 / 58.6 |  |
| 9 | 136.414 | 29.84 | air |  |
| 10 | -136.414 | 4.5 | 1.65160 / 58.6 |  |
| 11 | -69.007 | 5 | air |  |
| 12 | -40.624 | 8.13 | 1.60342 / 38.0 |  |
| 13 | -102.23 | 9.5 | 1.69680 / 55.5 |  |
| 14 | -52.141 | d14 | air |  |
| 15 | -84.252 | 8 | 1.56883 / 56.3 |  |
| 16 | -54.457 | 5.09 | air |  |
| 17 | -53.925 | 4 | 1.58913 / 61.0 |  |
| 18 | -106.058 | d18 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 255.1 | mm | 0.3 | printed | Example 2 |
| f_2 | focal length | position 2 | 244.5 | mm | 0.3 | printed | Example 2 |
| f_3 | focal length | position 3 | 247.1 | mm | 0.3 | printed | Example 2 |
| m_1 | magnification | position 1 | -1 |  | 0.001 | printed | Example 2 |
| m_2 | magnification | position 2 | -0.67 |  | 0.001 | printed | Example 2 |
| m_3 | magnification | position 3 | -1.414 |  | 0.001 | printed | Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances to the original and to the copy are not printed. They follow from the printed
  magnifications. The distance from original to copy then comes out the same at all three
  magnifications, 1025.21 mm, which confirms the table.
- Stop: the diaphragm stands in the middle of the second group, in the space after surface 9. Its place is
  not printed, so the middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
