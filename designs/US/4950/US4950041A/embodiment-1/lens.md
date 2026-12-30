# Camera lens, 3 elements, 254 mm, f/10

- lens: US4950041A/embodiment-1
- source: US4950041A
- example: Embodiment 1 (table I), in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 254
- f_number: 10
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Lockheed Missiles Space Company, Inc from the patent "Lens systems comprising
plastic and liquid lens elements". It has 3 elements with spherical surfaces only. The focal length
is 254 mm at f/10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.39023 | 1.804924 | 1.49176 / 57.46 | element 1 |
| 2 | -637.81965 | 0.036068 | 1.71035 / 20.95 | element 2 |
| 3 | 637.81965 | 1.804924 | 1.49176 / 57.46 | element 3 |
| 4 | -212.39023 | 251.99213 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 254 | mm | 1.3 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives lengths in inches. They were multiplied by 25.4 here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
