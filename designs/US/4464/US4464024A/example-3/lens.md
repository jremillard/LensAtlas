# Wide-angle lens of a microfilm reader for an image rotating prism, f/3.8, 23 times, example 3

- lens: US4464024A/example-3
- source: US4464024A
- example: Numerical example 3, in text.md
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

- Object at a distance of 23.8536 from surface 1.
- Stop: 0 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.44556 | 0.0623 | 1.64769 / 33.8 |  |
| 2 | -2.12113 | 0.0315 | air |  |
| 3 | -0.69222 | 0.0361 | 1.74077 / 27.8 |  |
| 4 | 0.52463 | 0.0679 | air |  |
| 5 | -0.88101 | 0.1638 | 1.78590 / 44.2 |  |
| 6 | -0.48693 | 0.0052 | air |  |
| 7 | 1.27673 | 0.1883 | 1.77250 / 49.6 |  |
| 8 | -0.4693 | 0.0497 | 1.66680 / 33.0 |  |
| 9 | -7.41892 | 0.2054 | air |  |
| 10 | 2.13087 | 0.0497 | 1.53996 / 59.5 |  |
| 11 | 0.67938 | 0.52806 | air |  |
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
- The radius of surface 6 is printed as -0.46930, the same number as surface 8. With it the focal
  length is 0.933 instead of 1. With -0.48693 the focal length is 1.0000 and the picture is as sharp
  as in the other examples up to the edge, so it is used. A change of surface 8 instead gives a five
  times larger blur at the edge.
- The table was read by an AI from the text of the patent and traced before it was taken.
