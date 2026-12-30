# Zoom eyepiece, 7 elements, 60.6 to 25.7 mm, f/3 to 1.5

- lens: US6124985A/embodiment-2
- source: US6124985A
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 60.6 to 25.7
- f_number: 3 to 1.5
- half_field_deg: 14.2 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom magnifier". It has 7
elements with spherical surfaces only. The focal length is 60.6 to 25.7 mm at f/3 to 1.5, with a
half field of 14.2 to 16.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 60.6 | 3 | 14.2 | 20.7 | 2 | 36.640997 |
| 2 | 25.7 | 1.5 | 16.3 | 5.57 | 17.13 | 34.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.77 | 4 | 1.60311 / 60.7 | element 1 |
| 2 | -1313.55 | d2 | air |  |
| 3 | -50.204 | 1.5 | 1.744 / 44.8 | element 2 |
| 4 | 42.615 | 3.39 | air |  |
| 5 | -26.724 | 1.5 | 1.65844 / 50.9 | element 3 |
| 6 | -323.65 | d6 | air |  |
| 7 | 65.354 | 9 | 1.49176 / 57.4 | element 4 |
| 8 | -41.905 | 0.2 | air |  |
| 9 | 300.08 | 3.5 | 1.78472 / 25.7 | element 5 |
| 10 | 45 | 12.9 | 1.62041 / 60.3 | element 6 |
| 11 | -45 | 0.2 | air |  |
| 12 | 40 | 8.8 | 1.51633 / 64.1 | element 7 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.64 | mm | 0.147 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 25.7 | mm | 0.103 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.08 | mm | 0.136 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is a zoom magnifier. The table runs from the eye to the object, so the eye stands in front of
  surface 1 and the object lies at the image plane of the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
