# Microscope scan lens, 11 elements, 60 mm

- lens: US12189107B2/example-1
- source: US12189107B2
- example: Example 1
- type: microscope scan lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- wavelength_um: 0.5876
- reading: program

## Description

A microscope scan lens by Nikon Corporation from the patent "Scanning optical system and
scanning-type confocal microscope". It has 11 elements with spherical surfaces only. The focal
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
| 1 | infinity | 49.6 | air |  |
| 2 | -24.993 | 10 | 1.5168 / 64.14 | element 1 |
| 3 | -139.937 | 10 | 1.49782 / 82.57 | element 2 |
| 4 | -48.433 | 0.2 | air |  |
| 5 | -133.208 | 6.55 | 1.48749 / 70.31 | element 3 |
| 6 | -63.122 | 0.2 | air |  |
| 7 | 183.869 | 10 | 1.49782 / 82.57 | element 4 |
| 8 | -65.464 | 2.7 | air |  |
| 9 | 162.003 | 11.3 | 1.456 / 91.36 | element 5 |
| 10 | -53.812 | 2.7 | 1.720467 / 34.7 | element 6 |
| 11 | infinity | 0.2 | air |  |
| 12 | 67.221 | 8.15 | 1.59319 / 67.9 | element 7 |
| 13 | -349.437 | 0.2 | air |  |
| 14 | 49.863 | 6.3 | 1.808095 / 22.8 | element 8 |
| 15 | 400.638 | 3.25 | 1.738 / 32.3 | element 9 |
| 16 | 25.831 | 2 | air |  |
| 17 | 26.049 | 13.65 | 1.456 / 91.36 | element 10 |
| 18 | -57.14 | 2.25 | 1.64 / 60.2 | element 11 |
| 19 | 31.799 | 30.2711 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | General Data, Fh = 60 |
| bf | paraxial focus from the last surface of the table |  | 30.2711 | mm | 0.121 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is the printed diameter of the laser beam.
- Field: the patent prints a field of view of 25.
