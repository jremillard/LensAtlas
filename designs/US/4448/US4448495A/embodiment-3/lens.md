# Zoom lens, 14 elements, 51.35 to 131.5 mm, f/3.5

- lens: US4448495A/embodiment-3
- source: US4448495A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 51.35 to 131.5
- f_number: 3.5
- half_field_deg: 23.6 to 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens system capable of very close range
photography". It has 14 elements with spherical surfaces only. The focal length is 51.35 to 131.5 mm
at f/3.5, with a half field of 23.6 to 9.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d11 | d14 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.35 | 3.5 | 23.6 | infinity | 3.496 | 27.945 | 9.661 | 40.003 |
| 2 | 131.5 | 3.5 | 9.05 | infinity | 35.967 | 3.069 | 2.065 | 40.003 |
| 3 | not given | 3.5 | not given | 420.865 | 7.276 | 31.396 | 11.51 | 40.003 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.108 | 1.7 | 1.80518 / 25.5 | element 1 |
| 2 | 52.045 | 7.7 | 1.6779 / 55.5 | element 2 |
| 3 | 271.045 | 0.1 | air |  |
| 4 | 73.746 | 5 | 1.66672 / 48.4 | element 3 |
| 5 | 669.887 | d5 | air |  |
| 6 | -596.84 | 1.25 | 1.6968 / 55.6 | element 4 |
| 7 | 23.177 | 5 | air |  |
| 8 | -187.747 | 1.15 | 1.78797 / 47.5 | element 5 |
| 9 | 80.762 | 0.5 | air |  |
| 10 | 36.04 | 3.1 | 1.80518 / 25.5 | element 6 |
| 11 | 178.634 | d11 | air |  |
| 12 | -48.836 | 1.15 | 1.67025 / 57.5 | element 7 |
| 13 | 88.471 | 2.95 | 1.67163 / 38.8 | element 8 |
| 14 | -145.23 | d14 | air |  |
| 15 | 644.641 | 3.25 | 1.62041 / 60.35 | element 9 |
| 16 | -54.649 | 0.1 | air |  |
| 17 | 39.937 | 6.1 | 1.51823 / 59 | element 10 |
| 18 | -366.908 | 0.1 | air |  |
| 19 | 22.847 | 5.6 | 1.51823 / 59 | element 11 |
| 20 | -274.443 | 2 | 1.79504 / 28.4 | element 12 |
| 21 | 27.085 | 35.55 | air |  |
| 22 | -17.44 | 2 | 1.67003 / 47.2 | element 13 |
| 23 | -23.786 | 0.1 | air |  |
| 24 | 119.773 | 4.55 | 1.6172 / 54 | element 14 |
| 25 | -81.958 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.35 | mm | 0.205 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.003 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 131.5 | mm | 0.526 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.003 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 3 is the setting for very close objects, "R = 0.6 m". R is taken as the distance from the
  object to the image: with the object distance that follows from it, 420.865, the image is at the
  printed place.
