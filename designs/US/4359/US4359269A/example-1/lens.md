# Zoom copying lens, F/5.7, 245.3 to 256 mm

- lens: US4359269A/example-1
- source: US4359269A
- example: Example 1, in text.md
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
- Stop: 15.05 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 150.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d14 | d18 |
|---|---|---|---|---|
| 1 | 450.024 | 3 | 3 | 449.973 |
| 2 | 535.263 | 17.997 | 17.997 | 334.741 |
| 3 | 350.71 | 14.174 | 14.174 | 526.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.969 | 4 | 1.51633 / 64.1 |  |
| 2 | 54.495 | 7.07 | air |  |
| 3 | 54.739 | 8 | 1.51823 / 59.0 |  |
| 4 | 80.535 | d4 | air |  |
| 5 | 51.496 | 9.1 | 1.69680 / 55.5 |  |
| 6 | 114.028 | 9.36 | 1.60342 / 38.0 |  |
| 7 | 40.394 | 5 | air |  |
| 8 | 65.366 | 4.5 | 1.65160 / 58.6 |  |
| 9 | 121.506 | 30.1 | air |  |
| 10 | -149.35 | 4.5 | 1.65160 / 58.6 |  |
| 11 | -74.67 | 5 | air |  |
| 12 | -42.391 | 11.05 | 1.57501 / 41.5 |  |
| 13 | -136.193 | 9.1 | 1.67000 / 57.4 |  |
| 14 | -56.934 | d14 | air |  |
| 15 | -97.001 | 8 | 1.51823 / 59.0 |  |
| 16 | -54.974 | 3.1 | air |  |
| 17 | -54.65 | 4 | 1.55963 / 61.2 |  |
| 18 | -114.084 | d18 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 256 | mm | 0.3 | printed | Example 1 |
| f_2 | focal length | position 2 | 245.3 | mm | 0.3 | printed | Example 1 |
| f_3 | focal length | position 3 | 248 | mm | 0.3 | printed | Example 1 |
| m_1 | magnification | position 1 | -1 |  | 0.001 | printed | Example 1 |
| m_2 | magnification | position 2 | -0.67 |  | 0.001 | printed | Example 1 |
| m_3 | magnification | position 3 | -1.414 |  | 0.001 | printed | Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances to the original and to the copy are not printed. They follow from the printed
  magnifications. The distance from original to copy then comes out the same at all three
  magnifications, 1027.88 mm, which confirms the table.
- Stop: the diaphragm stands in the middle of the second group, in the space after surface 9. Its place is
  not printed, so the middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
