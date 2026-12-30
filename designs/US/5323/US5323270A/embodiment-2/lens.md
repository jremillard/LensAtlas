# Camera lens, 9 elements, 392 mm, f/3.6

- lens: US5323270A/embodiment-2
- source: US5323270A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 9
elements with spherical surfaces only. The focal length is 392 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 204.548 | 11.8 | 1.49782 / 82.6 | element 1 |
| 2 | -933.163 | 1 | air |  |
| 3 | 137.181 | 16.6 | 1.49782 / 82.6 | element 2 |
| 4 | -741.847 | 4.1 | air |  |
| 5 | -602.191 | 5.2 | 1.7495 / 35.2 | element 3 |
| 6 | 378.609 | 52.18 | air |  |
| 7 | 122.943 | 3.5 | 1.76684 / 46.8 | element 4 |
| 8 | 68.55 | 2 | air |  |
| 9 | 67.73 | 10.4 | 1.4645 / 65.7 | element 5 |
| 10 | 506.871 | 27.08 | air |  |
| 11 | -536.039 | 5.7 | 1.6727 / 32.2 | element 6 |
| 12 | -89.868 | 2.5 | 1.5168 / 64.1 | element 7 |
| 13 | 122.103 | 3.85 | air |  |
| 14 | -216.174 | 2.5 | 1.54739 / 53.5 | element 8 |
| 15 | 88.049 | 18.33 | air |  |
| 16 | 228.492 | 5.7 | 1.5168 / 64.1 | element 9 |
| 17 | -123.591 | 56.5 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.1 |  |
| 19 | infinity | 95.95 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
