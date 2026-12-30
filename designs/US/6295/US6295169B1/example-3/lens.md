# Scanner lens, 4 elements, 100 mm

- lens: US6295169B1/example-3
- source: US6295169B1
- example: Example 3, table 6, in text.md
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
- Stop: 1.168 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/5 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.126 | 6.469 | 1.713 / 53.9 | glass LAK-8 (Sumita), element 1 |
| 2 | 92.865 | 0.647 | air |  |
| 3 | -229.755 | 1.651 | 1.6134 / 43.8 | glass KZFS-4 (Sumita), element 2 |
| 4 | 20.37 | 2.336 | air |  |
| 5 | 618.657 | 2.156 | 1.78472 / 25.7 | glass SF-11 (Sumita), element 3 |
| 6 | 42.29 | 0.586 | air |  |
| 7 | 41.07 | 8.262 | 1.805 / 39.6 | glass LASF-N2 (Sumita), element 4 |
| 8 | -69.345 | 85.40982 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3, table 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the numbers are for a focal length of 100 mm. The tables with the F-number, the
  magnification and the field are missing in the text.
- In use there are glass plates (index 1.52) of 6.47 and 1.51 mm on the object side and on the image
  side. The plots of the patent include them. They are not in the table.
- Stop: the text names no place for this example. It says that example 4 is the same except that its
  stop is between the third and the fourth lens. So the space behind the second lens is taken, as in
  examples 1 and 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
