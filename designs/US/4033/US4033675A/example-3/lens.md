# Wide-angle lens for large-format cameras

- lens: US4033675A/example-3
- source: US4033675A
- example: Example III
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 4.0
- half_field_deg: 50.0
- wavelength_um: 0.5876
- reading: AI

## Description

Two negative menisci in front, a cemented triplet, the stop, a cemented doublet and a small negative
meniscus behind. The small last group leaves room to tilt and shift the lens in a view camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.54 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.08 | 1.51118 / 50.9 |  |
| 2 | 144.15 | 4.15 | air |  |
| 3 | 46.154 | 2.31 | 1.61266 / 44.3 |  |
| 4 | 28.769 | 22.15 | air |  |
| 5 | 35.138 | 19.69 | 1.79877 / 44.27 |  |
| 6 | -46.031 | 1.23 | 1.67163 / 38.8 |  |
| 7 | 42 | 3.85 | 1.52 / 70.1 |  |
| 8 | 386.15 | 5.08 | air |  |
| 9 | -186.15 | 8.31 | 1.51835 / 60.3 |  |
| 10 | -18.4 | 14.62 | 1.61293 / 36.9 |  |
| 11 | -42.538 | 7.69 | air |  |
| 12 | -21.554 | 3.38 | 1.62299 / 58.1 |  |
| 13 | -42.738 | 64.65 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| bf | back focal length |  | 64.65 | mm | 0.259 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the third and the fourth lens group and prints no distance.
- Field: the table prints the full angle of 100°.
- The table was read by an AI from the text of the patent and traced before it was taken.
