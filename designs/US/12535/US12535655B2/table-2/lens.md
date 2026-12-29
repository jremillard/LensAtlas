# Microscope tube lens, 4 elements, 180 mm

- lens: US12535655B2/table-2
- source: US12535655B2
- example: Table 2
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5461
- reading: program

## Description

A microscope tube lens by Evident Corporation from the patent "Microscope objective". It has 4
elements with spherical surfaces only. The focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: image heights up to 13.25.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.95 | 8 | 1.48915 / 70.23 | element 1 |
| 2 | -38.132 | 3.3 | 1.83945 / 42.71 | element 2 |
| 3 | -95.72 | 0.67 | air |  |
| 4 | 85.872 | 6.05 | 1.83932 / 37.16 | element 3 |
| 5 | -50.111 | 3.3 | 1.65803 / 39.68 | element 4 |
| 6 | 41.656 | 156.5794 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | text: "The focal length of the tube lens 10 is 180 mm" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints that an image height of 10.6 is 80% of the largest one.
