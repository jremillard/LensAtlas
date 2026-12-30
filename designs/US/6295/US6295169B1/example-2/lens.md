# Scanner lens, 4 elements, 100 mm

- lens: US6295169B1/example-2
- source: US6295169B1
- example: Example 2, table 4, in text.md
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
- Stop: 1.6235 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/5 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.347 | 6.915 | 1.80235 / 46.7 | glass LASF-N6 (Sumita), element 1 |
| 2 | 65.917 | 1.512 | air |  |
| 3 | -478.025 | 4.33 | 1.68893 / 31.2 | glass SF-8 (Sumita), element 2 |
| 4 | 23.462 | 3.247 | air |  |
| 5 | 145.048 | 2.691 | 1.6134 / 43.8 | glass KZFS-4 (Sumita), element 3 |
| 6 | 23.648 | 9.115 | 1.744 / 44.9 | glass LAF-2 (Sumita), element 4 |
| 7 | -84.422 | 81.1499 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2, table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the numbers are for a focal length of 100 mm. The tables with the F-number, the
  magnification and the field are missing in the text.
- In use there are glass plates (index 1.52) of 6.49 and 1.52 mm on the object side and on the image
  side. The plots of the patent include them. They are not in the table.
- Stop: the text only says that the stop is between the second and the third lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
