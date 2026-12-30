# Wide-angle lens of a microfilm reader for an image rotating prism, f/3.8, 23 times, example 2

- lens: US4464024A/example-2
- source: US4464024A
- example: Numerical example 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.8
- half_field_deg: 22
- magnification: -0.043478260869565216
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon that throws microfilm onto the screen of a reader, enlarged 23 times. The light path
is listed from the screen to the film. The entrance pupil lies close to the front, so the prism in
front of the lens that turns the picture can be small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 23.8345 from surface 1.
- Stop: 0.0042 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.48399 | 0.0783 | 1.66755 / 41.9 |  |
| 2 | -2.63178 | 0.0456 | air |  |
| 3 | -0.70558 | 0.0361 | 1.69895 / 30.1 |  |
| 4 | 0.53163 | 0.111 | air |  |
| 5 | -1.14783 | 0.1254 | 1.77250 / 49.6 |  |
| 6 | -0.52277 | 0.0053 | air |  |
| 7 | 1.18547 | 0.1502 | 1.77250 / 49.6 |  |
| 8 | -0.59792 | 0.0494 | 1.62004 / 36.3 |  |
| 9 | -11.56119 | 0.138 | air |  |
| 10 | 2.64809 | 0.0494 | 1.57501 / 41.5 |  |
| 11 | 0.7028 | 0.55251 | air |  |
| 12 | infinity | 0.1162 | 1.51633 / 64.1 | glass plate of the film carrier |
| 13 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.02 | printed | text, all examples |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The examples are scaled to a focal length of 1. The lens is meant for 25 to 35 mm.
- Object distance: calculated from the printed magnification of 1/23. The screen lies there.
- The film lies against the glass plate of the carrier. The patent gives its thickness (0.1162) and
  index, but no place for it. It is set directly on the film here, and the space before it is the
  calculated one.
- The Abbe number of the glass plate is printed as 6.41. 64.1 is meant.
- The image rotating prism in front of the lens is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
