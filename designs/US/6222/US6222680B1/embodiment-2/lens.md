# Zoom projection lens, 12 elements, 0.99991 to 1.2548 mm, f/1.84

- lens: US6222680B1/embodiment-2
- source: US6222680B1
- example: Embodiment 2, tables 3 and 4, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.99991 to 1.2548
- f_number: 1.84
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 12
elements with spherical surfaces only. The focal length is 0.99991 to 1.2548 mm at f/1.84. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d6 | d10 | d13 | d15 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.99991 | 79.9 | 1.84 | 0.26396 | 0.74734 | 0.28559 | 0.30557 | 0.03914478 |
| 2 | 1.1219 | 79.9 | not given | 0.21488 | 0.55672 | 0.35291 | 0.47795 | 0.04239552 |
| 3 | 1.2548 | 79.9 | not given | 0.17774 | 0.36503 | 0.40968 | 0.65001 | 0.04633046 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.9962 | 0.11428 | 1.60548 / 60.7 | element 1 |
| 2 | -2.8392 | 0.00373 | air |  |
| 3 | 5.586 | 0.03743 | 1.48915 / 70.4 | element 2 |
| 4 | 0.7072 | 0.26004 | air |  |
| 5 | -0.8752 | 0.0317 | 1.673414 / 47.2 | element 3 |
| 6 | 2.5285 | d6 | air |  |
| 7 | -5.7548 | 0.12374 | 1.77621 / 49.6 | element 4 |
| 8 | -1.1045 | 0.04184 | air |  |
| 9 | 1.3694 | 0.08509 | 1.8108 / 40.7 | element 5 |
| 10 | 3.7703 | d10 | air |  |
| 11 | 1.1005 | 0.04106 | 1.8393 / 37.3 | element 6 |
| 12 | 0.642 | 0.2058 | 1.62555 / 58.1 | element 7 |
| 13 | -3.5844 | d13 | air |  |
| 14 | 1.232 | 0.02807 | 1.85507 / 23.8 | element 8 |
| 15 | 0.7375 | d15 | air |  |
| 16 | -0.6187 | 0.04583 | 1.85507 / 23.8 | element 9 |
| 17 | 15.2791 | 0.20391 | 1.67341 / 47.2 | element 10 |
| 18 | -0.8782 | 0.00374 | air |  |
| 19 | infinity | 0.16189 | 1.77621 / 49.6 | element 11 |
| 20 | -1.4388 | 0.16906 | air |  |
| 21 | 1.9085 | 0.14443 | 1.85507 / 23.8 | element 12 |
| 22 | infinity | 0.27308 | air |  |
| 23 | infinity | 0.8626 | 1.51825 / 64.1 | filters and prism as one block |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of group 1 divided by the focal length of the lens at position 1 | surfaces 1 to 6 | -0.7 |  | 0.012 | printed | table 7 in text.md |
| f_group2 | focal length of group 2 divided by the focal length of the lens at position 1 | surfaces 7 to 10 | 1.04 |  | 0.012 | printed | table 7 in text.md |
| f_group5 | focal length of group 5 divided by the focal length of the lens at position 1 | surfaces 16 to 24 | 1.34 |  | 0.012 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: not given in the text. The numbers are for a focal length of about 1 at the wide end; the
  text names mm. The table prints a "conjugate distance" for the wide end. It is taken here as the
  distance from the screen to surface 1. The angle and the size of the picture are not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
