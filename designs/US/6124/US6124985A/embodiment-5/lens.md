# Zoom eyepiece, 8 elements, 60.6 to 25.7 mm, f/3.8 to 1.6

- lens: US6124985A/embodiment-5
- source: US6124985A
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 60.6 to 25.7
- f_number: 3.8 to 1.6
- half_field_deg: 14 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom magnifier". It has 8
elements with spherical surfaces only. The focal length is 60.6 to 25.7 mm at f/3.8 to 1.6, with a
half field of 14 to 14.4 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d15 |
|---|---|---|---|---|---|---|
| 1 | 60.6 | 3.8 | 14 | 22.76 | 2 | 35.929259 |
| 2 | 25.7 | 1.6 | 14.4 | 4.72 | 20.04 | 33.546572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.662 | 3.7 | 1.60311 / 60.7 | element 1 |
| 2 | 379.4 | d2 | air |  |
| 3 | -238.662 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 35.885 | 3.72 | air |  |
| 5 | -23.956 | 1.5 | 1.49176 / 57.4 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 132.519 | 3.5 | 1.49176 / 57.4 | element 4 |
| 8 | -92.684 | 0.2 | air |  |
| 9 | 96.933 | 7 | 1.6516 / 58.5 | element 5 |
| 10 | -80.683 | 0.2 | air |  |
| 11 | 524.14 | 3.5 | 1.80518 / 25.4 | element 6 |
| 12 | 46.07 | 11 | 1.6516 / 58.5 | element 7 |
| 13 | -53.018 | 0.2 | air |  |
| 14 | 102.35 | 6 | 1.48749 / 70.2 | element 8 |
| 15 | -87.1 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.92 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 25.7 | mm | 0.103 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.54 | mm | 0.134 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is a zoom magnifier. The table runs from the eye to the object, so the eye stands in front of
  surface 1 and the object lies at the image plane of the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
