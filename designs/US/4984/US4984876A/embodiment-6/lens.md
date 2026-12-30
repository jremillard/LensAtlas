# Zoom lens, 8 elements, 24.6 to 10.25 mm, f/1.63

- lens: US4984876A/embodiment-6
- source: US4984876A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.6 to 10.25
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 24.6 to 10.25 mm at f/1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 24.6 | 1.63 | not given | 13.504 | 3.2 | 2.852468 |
| 2 | not given | 1.63 | not given | 6.742 | 13.695 | 2.852305 |
| 3 | 10.25 | 1.63 | not given | 1 | 17.408 | 2.852316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.367 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 18.677 | 1.2 | air |  |
| 3 | 21.798 | 4.6 | 1.713 / 53.93 | element 2 |
| 4 | -103.356 | d4 | air |  |
| 5 | -67.611 | 1 | 1.713 / 53.93 | element 3 |
| 6 | 9.766 | 1.7 | air |  |
| 7 | 9.581 | 2.3 | 1.84666 / 23.8 | element 4 |
| 8 | 11.184 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.9 | 3.5 | 1.78831 / 47.32 | element 5 |
| 11 | -53.032 | 2.9 | air |  |
| 12 | -11.953 | 4.3 | 1.84666 / 23.8 | element 6 |
| 13 | 13.464 | 0.8 | air |  |
| 14 | 64.746 | 3.1 | 1.78831 / 47.32 | element 7 |
| 15 | -13.641 | 0.1 | air |  |
| 16 | 12.387 | 3 | 1.78831 / 47.32 | element 8 |
| 17 | 52.57 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 61.12 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6 | mm | 0.0984 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 10.25 | mm | 0.041 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also prints a middle position, 6.742 and 13.695 for the spaces 4 and 8, but not its
  focal length. It is left out here.
