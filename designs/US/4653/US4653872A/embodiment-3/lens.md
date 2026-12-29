# Zoom lens, 13 elements, 12.5 to 75 mm, f/1.6

- lens: US4653872A/embodiment-3
- source: US4653872A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.5 to 75
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 12.5 to 75 mm at f/1.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12.5 | 1.6 | not given | 1.765 | 44.91 | 2.136 | 20.20782 |
| 2 | 30.6 | 1.6 | not given | 19.495 | 21.485 | 7.831 | 20.206253 |
| 3 | 75 | 1.6 | not given | 30.648 | 1.625 | 16.538 | 20.200779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.794 | 1.4 | 1.5914 / 31 | element 1 |
| 2 | 44.763 | 10.5 | 1.4911 / 56.6 | element 2 |
| 3 | -166.58 | 0.2 | air |  |
| 4 | 51.712 | 5 | 1.4911 / 56.6 | element 3 |
| 5 | 524.796 | d5 | air |  |
| 6 | 64.079 | 1 | 1.4911 / 56.6 | element 4 |
| 7 | 18.833 | 6.8 | air |  |
| 8 | -31.706 | 1 | 1.4911 / 56.6 | element 5 |
| 9 | 14.579 | 3.5 | 1.5914 / 31 | element 6 |
| 10 | 31.257 | d10 | air |  |
| 11 | 34.936 | 5 | 1.4911 / 56.6 | element 7 |
| 12 | -35.182 | 0.1 | air |  |
| 13 | 19.512 | 9 | 1.5014 / 56.6 | element 8 |
| 14 | -17.161 | 1 | 1.5914 / 31 | element 9 |
| 15 | 57.128 | d15 | air |  |
| 16 | -19.28 | 1 | 1.4911 / 56.6 | element 10 |
| 17 | 11.647 | 11.6 | air |  |
| 18 | 108.097 | 5 | 1.4911 / 56.6 | element 11 |
| 19 | -14.194 | 0.1 | air |  |
| 20 | 25.312 | 7 | 1.4911 / 56.6 | element 12 |
| 21 | -11.895 | 1 | 1.5914 / 31 | element 13 |
| 22 | -88.022 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.5 | mm | 0.05 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.22 | mm | 0.0809 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 30.6 | mm | 0.122 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.22 | mm | 0.0809 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 75 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.22 | mm | 0.0809 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
