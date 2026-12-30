# Afocal adapter between microscope objective and zoom tube, 1.08x

- lens: US11156824B2/table-3
- source: US11156824B2
- example: Table 3 in text.md, correction element 101 of Fig. 8
- type: afocal telescope
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.54607
- reading: AI

## Description

A small Galilei telescope of two cemented lenses by Carl Zeiss Microscopy, from the patent "Digital
microscope and method for optimising the work process in a digital microscope". It sits between an
objective and the zoom of a digital microscope and evens out a difference in magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a beam of 10 mm for
  drawings.
- Field: not given in the text.
- Image: at infinity. The light leaves nearly parallel; the last thickness, 100 mm, is only for
  drawings and is not from the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.05 | 4.717 | 1.65222 / 33.56 | first group |
| 2 | -55.484 | 2.354 | 1.4891 / 70.23 | cemented |
| 3 | 37.935 | 20 | air |  |
| 4 | -19.502 | 3.25 | 1.67763 / 32.0 | second group |
| 5 | 220.56 | 4.156 | 1.4996 / 66.78 | cemented |
| 6 | -19.736 | 100 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of the first group, surfaces 1 to 3 |  | 177.57 | mm | 0.7 | printed | Table 3 |
| f_group2 | focal length of the second group, surfaces 4 to 6 |  | -164.13 | mm | 0.7 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the last radius is printed 19.736 and taken as -19.736. Only so do the printed
  focal length of the last lens (36.47) and of the second group (-164.13) follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
