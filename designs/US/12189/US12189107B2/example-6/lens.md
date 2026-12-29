# Microscope scan lens, 10 elements, 60 mm

- lens: US12189107B2/example-6
- source: US12189107B2
- example: Example 6
- type: microscope scan lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- wavelength_um: 0.5876
- reading: program

## Description

A microscope scan lens by Nikon Corporation from the patent "Scanning optical system and
scanning-type confocal microscope". It has 10 elements with spherical surfaces only. The focal
length is 60 mm.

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
| 1 | infinity | 52.7 | air |  |
| 2 | -23.3121 | 8 | 1.458504 / 67.85 | element 1 |
| 3 | -83.9105 | 7 | 1.49782 / 82.57 | element 2 |
| 4 | -38.1125 | 8 | air |  |
| 5 | -416.3051 | 9 | 1.456 / 91.36 | element 3 |
| 6 | -45.3519 | 0.5 | air |  |
| 7 | 161.0017 | 11 | 1.456 / 91.36 | element 4 |
| 8 | -49.1879 | 2.5 | 1.720467 / 34.7 | element 5 |
| 9 | -147.7998 | 0.5 | air |  |
| 10 | 48.8897 | 8.5 | 1.59319 / 67.9 | element 6 |
| 11 | 459.9026 | 0.5 | air |  |
| 12 | 48.2794 | 6.5 | 1.808095 / 22.8 | element 7 |
| 13 | 153.1202 | 2.5 | 1.738 / 32.3 | element 8 |
| 14 | 24.6361 | 2.5 | air |  |
| 15 | 24.89 | 12.5 | 1.456 / 91.36 | element 9 |
| 16 | -61.8989 | 2.5 | 1.64 / 60.2 | element 10 |
| 17 | 28.8701 | 30.2538 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | General Data, Fh = 60 |
| bf | paraxial focus from the last surface of the table |  | 30.2538 | mm | 0.121 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is the printed diameter of the laser beam.
- Field: the patent prints a field of view of 25.
