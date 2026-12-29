# Microscope scan lens, 9 elements, 60 mm

- lens: US12189107B2/example-4
- source: US12189107B2
- example: Example 4
- type: microscope scan lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- wavelength_um: 0.5876
- reading: program

## Description

A microscope scan lens by Nikon Corporation from the patent "Scanning optical system and
scanning-type confocal microscope". It has 9 elements with spherical surfaces only. The focal length
is 60 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 6.
- Field: image heights up to 12.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 53.4 | air |  |
| 2 | -25.0242 | 12.5 | 1.5168 / 64.14 | element 1 |
| 3 | -54.1369 | 6 | air |  |
| 4 | -640.8906 | 9.5 | 1.456 / 91.36 | element 2 |
| 5 | -41.7085 | 0.5 | air |  |
| 6 | 178.2157 | 12.5 | 1.49782 / 82.57 | element 3 |
| 7 | -42.4059 | 2.7 | 1.720467 / 34.7 | element 4 |
| 8 | -108.8746 | 0.2 | air |  |
| 9 | 56.5598 | 8.5 | 1.59319 / 67.9 | element 5 |
| 10 | -1309.3827 | 0.2 | air |  |
| 11 | 47.411 | 7.5 | 1.808095 / 22.8 | element 6 |
| 12 | 240.8185 | 3 | 1.738 / 32.3 | element 7 |
| 13 | 21.5861 | 2 | air |  |
| 14 | 21.7736 | 14.5 | 1.456 / 91.36 | element 8 |
| 15 | -57.1461 | 2.5 | 1.6516 / 58.57 | element 9 |
| 16 | 31.4253 | 30.5716 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | General Data, Fh = 60 |
| bf | paraxial focus from the last surface of the table |  | 30.5716 | mm | 0.122 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is the printed diameter of the laser beam.
- Field: the patent prints a field of view of 25.
