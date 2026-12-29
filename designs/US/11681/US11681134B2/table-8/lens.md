# Microscope tube lens, 2 elements, 195 mm

- lens: US11681134B2/table-8
- source: US11681134B2
- example: Table 8
- type: microscope tube lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- wavelength_um: 0.5461
- reading: program

## Description

A microscope tube lens by Carl Zeiss Microscopy GmbH from the patent "Tube system". It has 2
elements with spherical surfaces only. The focal length is 195 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 19.5.
- Field: image heights up to 12.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air |  |
| 2 | infinity | 155 | air |  |
| 3 | 121.921 | 2.5 | 1.66 / 39.5 | element 1 |
| 4 | 63.494 | 1.2 | air |  |
| 5 | 63.861 | 10 | 1.49 / 70.2 | element 2 |
| 6 | -202.192 | 10 | air |  |
| 7 | infinity | 0 | 1.52 / 64 |  |
| 8 | infinity | 180.76 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | line after the table: 195 mm |
| bf | paraxial focus from the last surface of the table |  | 180.76 | mm | 0.723 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.05 on the side of the image.
- Field: the patent prints a field number of 25.
