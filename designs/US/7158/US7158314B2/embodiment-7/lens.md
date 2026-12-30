# Endoscope objective, 6 elements, 2.27 to 2.39 mm

- lens: US7158314B2/embodiment-7
- source: US7158314B2
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 2.27 to 2.39
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.176 to -0.676

## Description

A camera lens by Pentax Corporation from the patent "Imaging-optical system". It has 6 elements with
spherical surfaces only. The focal length is 2.27 to 2.39 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | magnification | object distance | d5 | d8 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.27 | not given | not given | -0.176 | 11.562 | 0.827 | 1.296 | 2.594 |
| 2 | 2.39 | not given | not given | -0.676 | 2.893 | 0.318 | 0.392 | 4.006 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.386 | 1.883 / 40.8 | element 1 |
| 2 | 2.641 | 0.868 | 1.92286 / 18.9 | element 2 |
| 3 | 7.63 | 0.157 | air |  |
| 4 | -55.408 | 0.29 | 1.84666 / 23.8 | element 3 |
| 5 | 9.391 | d5 | air |  |
| 6 | infinity | 0.058 | air | stop |
| 7 | -1.799 | 1.303 | 1.7725 / 49.6 | element 4 |
| 8 | -1.563 | d8 | air |  |
| 9 | 22.265 | 0.482 | 1.92286 / 18.9 | element 5 |
| 10 | 4.783 | 1.321 | 1.7725 / 49.6 | element 6 |
| 11 | -3.791 | d11 | air |  |
| 12 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.27 | mm | 0.00908 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 2.39 | mm | 0.00956 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Endoscope objective. The object distances are calculated from the printed magnifications, -0.176
  and -0.676.
- The patent prints the effective F-number on the image side: 8.2 and 9.0.
- The diaphragm is 0.827 behind surface 5 at position 1 and 0.318 at position 2, so it moves with
  surface 6 of the patent.
- The patent gives the stop only in words, 0.058 in front of its surface 6. It is surface 6 here, so
  the later surfaces have a number that is higher by one than in the patent.
