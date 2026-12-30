# Endoscope objective, 10 elements, 1.18 to 1.35 mm, f/4.67 to 5.14

- lens: US11751754B2/example-3
- source: US11751754B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.18 to 1.35
- f_number: 4.67 to 5.14
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system, image
pickup apparatus, endoscope and endoscope system". It has 10 elements with spherical surfaces only.
The focal length is 1.18 to 1.35 mm at f/4.67 to 5.14. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1.18 | 4.668 | not given | 1.89287 | 0.2525 | -0.063831 |
| 2 | 1.35 | 5.144 | not given | 0.3152 | 1.83017 | -0.576601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3681 | 1.883 / 40.76 | element 1 |
| 2 | 1.2615 | 1.2912 | air |  |
| 3 | -2.2203 | 0.3205 | 1.883 / 40.76 | element 2 |
| 4 | 2.4126 | 1.0395 | 1.80518 / 25.42 | element 3 |
| 5 | -2.894 | 1.5151 | air |  |
| 6 | -5.9112 | 0.6278 | 1.51633 / 64.14 | element 4 |
| 7 | -2.6222 | 0.3366 | 1.883 / 40.76 | element 5 |
| 8 | -2.7053 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 2.6146 | 0.4196 | 1.48749 / 70.23 | element 6 |
| 11 | -3.4652 | 0.3366 | 1.74077 / 27.79 | element 7 |
| 12 | 433.6892 | d12 | air |  |
| 13 | 12.354 | 0.3366 | 1.48749 / 70.23 | element 8 |
| 14 | 2.0603 | 0.2092 | air |  |
| 15 | 3.0328 | 0.9456 | 1.51742 / 52.43 | element 9 |
| 16 | -2.7662 | 0.3366 | 1.95906 / 17.47 | element 10 |
| 17 | -3.592 | 1.0222 | air |  |
| 18 | infinity | 6.2581 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.18 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.35 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
