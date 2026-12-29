# Microscope tube lens, 2 elements, 180 mm

- lens: US11681134B2/table-2
- source: US11681134B2
- example: Table 2
- type: microscope tube lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5461
- reading: program

## Description

A microscope tube lens by Carl Zeiss Microscopy GmbH from the patent "Tube system". It has 2
elements with spherical surfaces only. The focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 18.
- Field: image heights up to 12.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air |  |
| 2 | infinity | 165 | air |  |
| 3 | 161.845 | 6.5 | 1.49 / 70.2 | element 1 |
| 4 | -65.407 | 2.4 | 1.66 / 39.5 | element 2 |
| 5 | -127.725 | 10 | air |  |
| 6 | infinity | 20 | 1.52 / 64 |  |
| 7 | infinity | 154.25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | line after the table: 180 mm |
| bf | paraxial focus from the last surface of the table |  | 154.25 | mm | 0.617 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.05 on the side of the image.
- Field: the patent prints a field number of 25.
