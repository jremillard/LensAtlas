# Telephoto lens, 10 elements, 100 mm, f/2

- lens: US4527868A/embodiment-3-table-3
- source: US4527868A
- example: Embodiment 3 table 3 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large-aperture ratio telephoto lens
system". It has 10 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a
half field of 5.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.1219 | 7.9999 | 1.497 / 81.61 | element 1 |
| 2 | -158.9389 | 0.1996 | air |  |
| 3 | 45.6746 | 6.3984 | 1.497 / 81.61 | element 2 |
| 4 | 170.9999 | 2.1976 | air |  |
| 5 | -246.007 | 3.2008 | 1.63636 / 35.37 | element 3 |
| 6 | 48.573 | 14.0001 | air |  |
| 7 | 36.0737 | 4.8006 | 1.7725 / 49.66 | element 4 |
| 8 | 79.1667 | 2.8003 | air |  |
| 9 | 25.9565 | 2 | 1.54072 / 47.2 | element 5 |
| 10 | 18.5907 | 6.4 | air |  |
| 11 | 252.3552 | 3.2 | 1.62588 / 35.7 | element 6 |
| 12 | -45.66 | 1.6 | 1.58913 / 60.97 | element 7 |
| 13 | 33.7926 | 13.1999 | air |  |
| 14 | 93.274 | 3.1983 | 1.734 / 51.49 | element 8 |
| 15 | -43.1743 | 1.2006 | air |  |
| 16 | -45.7817 | 1.2 | 1.58144 / 40.75 | element 9 |
| 17 | 27.9911 | 2.8 | 1.58913 / 60.97 | element 10 |
| 18 | 1418.8106 | 31.39873 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 table 3 in text.md |
| f_g1 | focal length, surfaces 1 to 6 |  | 148.9 | mm | 0.5956 | printed | lens table of Embodiment 3 table 3 in text.md |
| f_g2 | focal length, surfaces 7 to 13 |  | -184.5 | mm | 0.738 | printed | lens table of Embodiment 3 table 3 in text.md |
| f_g3 | focal length, surfaces 14 to 18 |  | 80.9 | mm | 0.3236 | printed | lens table of Embodiment 3 table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens named embodiment-3 in this folder is another table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
