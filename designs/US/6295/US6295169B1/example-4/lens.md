# Scanner lens, 4 elements, 100 mm

- lens: US6295169B1/example-4
- source: US6295169B1
- example: Example 4, table 8, in text.md
- type: scanner lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 4 elements with spherical surfaces only. The focal length is 100
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.5385 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/5 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.077 | 6.472 | 1.713 / 53.9 | glass LAK-8 (Sumita), element 1 |
| 2 | 92.028 | 0.647 | air |  |
| 3 | -202.893 | 2.726 | 1.6134 / 43.8 | glass KZFS-4 (Sumita), element 2 |
| 4 | 21.782 | 1.293 | air |  |
| 5 | 398.14 | 2.216 | 1.78472 / 25.7 | glass SF-11 (Sumita), element 3 |
| 6 | 42.097 | 1.077 | air |  |
| 7 | 43.687 | 8.339 | 1.806 / 40.7 | glass LASF-N1 (Sumita), element 4 |
| 8 | -67.506 | 85.30942 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 4, table 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the numbers are for a focal length of 100 mm. The tables with the F-number, the
  magnification and the field are missing in the text.
- In use there are glass plates (index 1.52) of 6.47 and 1.51 mm on the object side and on the image
  side. The plots of the patent include them. They are not in the table.
- Stop: the text only says that the stop is between the third and the fourth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
