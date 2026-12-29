# Microscope scan lens, 11 elements, 60 mm

- lens: US12189107B2/example-5
- source: US12189107B2
- example: Example 5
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
| 1 | infinity | 53.1 | air |  |
| 2 | -23.379 | 5 | 1.5168 / 64.14 | element 1 |
| 3 | -521.0717 | 9 | 1.456 / 91.36 | element 2 |
| 4 | -36.5677 | 9 | air |  |
| 5 | -186.5659 | 6.5 | 1.49782 / 82.57 | element 3 |
| 6 | -55.9777 | 0.2 | air |  |
| 7 | 323.4123 | 8 | 1.49782 / 82.57 | element 4 |
| 8 | -70.7578 | 0.2 | air |  |
| 9 | 75.9315 | 9.5 | 1.456 / 91.36 | element 5 |
| 10 | -109.1223 | 2.5 | 1.720467 / 34.7 | element 6 |
| 11 | 747.788 | 0.2 | air |  |
| 12 | 46.4635 | 6.5 | 1.49782 / 82.57 | element 7 |
| 13 | 136.4644 | 0.2 | air |  |
| 14 | 60.2797 | 3 | 1.738 / 32.3 | element 8 |
| 15 | 22.4138 | 6 | 1.808095 / 22.8 | element 9 |
| 16 | 28.1885 | 2.5 | air |  |
| 17 | 29.5269 | 11 | 1.456 / 91.36 | element 10 |
| 18 | -60.8791 | 2.5 | 1.6516 / 58.57 | element 11 |
| 19 | 31.8482 | 30.3736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | General Data, Fh = 60 |
| bf | paraxial focus from the last surface of the table |  | 30.3736 | mm | 0.121 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is the printed diameter of the laser beam.
- Field: the patent prints a field of view of 25.
