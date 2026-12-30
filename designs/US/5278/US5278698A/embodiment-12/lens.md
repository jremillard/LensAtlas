# Zoom projection lens, 7 elements, 80 to 120 mm, f/5.6 to 6.38

- lens: US5278698A/embodiment-12
- source: US5278698A
- example: Embodiment 12, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 120
- f_number: 5.6 to 6.38
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 7 elements with spherical surfaces only. The focal length is 80 to 120 mm at f/5.6 to
6.38. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | s6 | d14 |
|---|---|---|---|---|---|---|
| 1 | 80 | 5.6 | not given | 93.937 | 60.276 | 150.114802 |
| 2 | 100 | not given | not given | 67.189 | 33.528 | 172.209806 |
| 3 | 120 | 6.38 | not given | 49.27 | 15.609 | 194.390902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -145.917 | 3 | 1.51633 / 64.1 | element 1 |
| 2 | 65.931 | 14.894 | air |  |
| 3 | -299.924 | 3 | 1.51633 / 64.1 | element 2 |
| 4 | 82.904 | 2 | air |  |
| 5 | 79.9 | 4.689 | 1.62004 / 36.3 | element 3 |
| 6 | -704.41 | d6 | air |  |
| 7 | 131.719 | 6.454 | 1.51633 / 64.1 | element 4 |
| 8 | -133.267 | 0 | air |  |
| 9 | 47.161 | 7.19 | 1.62004 / 36.3 | element 5 |
| 10 | 389.047 | 6.247 | air |  |
| 11 | -410.889 | 2.5 | 1.80518 / 25.4 | element 6 |
| 12 | 46.799 | 32.831 | air |  |
| 13 | 307.056 | 6.6 | 1.51633 / 64.1 | element 7 |
| 14 | -87.926 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 150.115 | mm | 0.6 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 172.21 | mm | 0.689 | printed | lens table of Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 194.392 | mm | 0.778 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent prints d0 = 95.483, the distance from the aperture diaphragm to the last surface.
  s6 follows from it.
- Close objects: the patent also prints d6 for a screen at 4.25 m and 2.25 m.
