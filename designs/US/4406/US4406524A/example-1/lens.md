# Wide-angle attachment for cameras in air and under water

- lens: US4406524A/example-1
- source: US4406524A
- example: Example I, in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Four lenses of acrylic plastic that are put in front of a camera lens and make its field 0.60 times
wider. The light leaves them parallel, so the focus of the camera stays. The first and the last
surface are curved so that the focus also stays when the space on both sides is water.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- No image: the light leaves the attachment parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177 | 17 | 1.4921 |  |
| 2 | 28.29 | 5 | air |  |
| 3 | -49.35 | 3 | 1.4921 |  |
| 4 | 49.35 | 8.45 | air |  |
| 5 | 60.54 | 13.3 | 1.4921 |  |
| 6 | -60.54 | 5 | air |  |
| 7 | 68.8 | 7 | 1.4921 |  |
| 8 | 556.8 | 20 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the first two lenses |  | -28.3508 | mm | 0.01 | printed | Example I, in text.md: F1, with two pairs of digits exchanged |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: F1 is printed -23.5085 for both examples. Both tables give -28.35, so the printed number
  should be -28.3508: the same digits in another order.
- F2 is printed 60.3543. The table gives 47.43, and only with this value does the light leave
  parallel (-1604 mm focal length of the whole). So F2 seems to be wrong and is not used as an
  expected value.
- Calculated angular magnification: 0.601. In water (index 1.339) on both sides the light is
  parallel as well.
- The outer rings of the first surface, which have other radii, are described but their radii are
  not printed. The radius here is the one of the middle.
- The last thickness is only a place to look at the light. The distance to the camera lens is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
