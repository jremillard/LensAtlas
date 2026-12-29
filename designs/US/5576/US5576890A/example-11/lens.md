# Zoom lens, 15 elements, 35.91 to 77.79 mm, f/2.9

- lens: US5576890A/example-11
- source: US5576890A
- example: Example 11, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35.91 to 77.79
- f_number: 2.9
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 35.91 to 77.79 mm at f/2.9, with a half field of 31.1 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.91 | 2.9 | 31.1 | 18.02 | 40.13 | 6.91 | 13.17 | 38.537283 |
| 2 | 77.79 | 2.9 | not given | 17.94 | 2.52 | 21.23 | 2.94 | 48.796401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 684.66 | 2.62 | 1.80518 / 25.4 | element 1 |
| 2 | -1055.76 | 0.2 | air |  |
| 3 | 149.76 | 2.1 | 1.713 / 53.8 | element 2 |
| 4 | 53.3 | d4 | air |  |
| 5 | -488.25 | 2 | 1.7725 / 49.6 | element 3 |
| 6 | 44.81 | 0.53 | air |  |
| 7 | 43.27 | 3.5 | 1.84666 / 23.9 | element 4 |
| 8 | 78.34 | d8 | air |  |
| 9 | 84.43 | 1.2 | 1.84666 / 23.8 | element 5 |
| 10 | 30.98 | 7.2 | 1.55963 / 61.2 | element 6 |
| 11 | -1529.08 | 0.15 | air |  |
| 12 | 50.67 | 6 | 1.6516 / 58.5 | element 7 |
| 13 | -110.42 | 0.15 | air |  |
| 14 | 40.57 | 3.3 | 1.6516 / 58.5 | element 8 |
| 15 | 71.98 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | -145.1 | 3 | 1.84666 / 23.8 | element 9 |
| 18 | -34.13 | 1.2 | 1.60311 / 60.7 | element 10 |
| 19 | 112.83 | 2 | air |  |
| 20 | -42.83 | 1.4 | 1.60311 / 60.7 | element 11 |
| 21 | 66.44 | d21 | air |  |
| 22 | 347.07 | 5 | 1.55963 / 61.2 | element 12 |
| 23 | -26.27 | 1.5 | 1.80518 / 25.4 | element 13 |
| 24 | -35.22 | 0.15 | air |  |
| 25 | 104.39 | 5 | 1.713 / 53.8 | element 14 |
| 26 | -51.25 | 5.44 | air |  |
| 27 | -30.94 | 1.35 | 1.84666 / 23.8 | element 15 |
| 28 | -84.63 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.91 | mm | 0.144 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 77.79 | mm | 0.311 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
