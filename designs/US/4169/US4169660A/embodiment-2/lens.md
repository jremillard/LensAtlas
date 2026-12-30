# Zoom lens, 10 elements, 100 to 200 mm, f/3.5

- lens: US4169660A/embodiment-2
- source: US4169660A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 200
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 10 elements
with spherical surfaces only. The focal length is 100 to 200 mm at f/3.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d19 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | not given | 99.8316 | 121.182743 |
| 2 | 141.421 | 3.5 | not given | 42.9479 | 148.647626 |
| 3 | 200 | 3.5 | not given | 2.7253 | 187.498874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.703 | 18.6 | 1.62041 / 60.3 | element 1 |
| 2 | 769.754 | 6.3 | air |  |
| 3 | 671.617 | 10.6 | 1.80454 / 39.5 | element 2 |
| 4 | -971.891 | 4.3 | 1.67003 / 47.2 | element 3 |
| 5 | 65.723 | 19.4 | air |  |
| 6 | 6124.694 | 4.3 | 1.62041 / 60.3 | element 4 |
| 7 | 205.649 | 15.7 | air |  |
| 8 | 96.714 | 8.6 | 1.80518 / 25.5 | element 5 |
| 9 | 141.027 | d9 | air |  |
| 10 | 311.7 | 7.1 | 1.6968 / 55.6 | element 6 |
| 11 | -394.694 | 0.3 | air |  |
| 12 | 83.54 | 9.4 | 1.62041 / 60.3 | element 7 |
| 13 | 216.683 | 0.3 | air |  |
| 14 | 61.466 | 9.7 | 1.60311 / 60.7 | element 8 |
| 15 | 110.186 | 11.1 | air |  |
| 16 | 540.08 | 8.9 | 1.80518 / 25.5 | element 9 |
| 17 | 51.494 | 16 | air |  |
| 18 | 258.971 | 8.9 | 1.70154 / 41.1 | element 10 |
| 19 | -137.347 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 121.04 | mm | 0.484 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 141.421 | mm | 0.566 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 148.469 | mm | 0.594 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 187.254 | mm | 0.749 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as -671.617 and taken as 671.617. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
