# Zoom projection lens, 12 elements, 33.17 to 43.13 mm, f/1.7 to 2

- lens: US6633436B2/embodiment-9
- source: US6633436B2
- example: Embodiment 9, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.17 to 43.13
- f_number: 1.7 to 2
- half_field_deg: 25.8 to 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Optical system, projection optical
system, image projection apparatus having it, and image pickup apparatus". It has 12 elements with
spherical surfaces only. The focal length is 33.17 to 43.13 mm at f/1.7 to 2, with a half field of
25.8 to 20.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d15 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 33.17 | 1.7 | 25.8 | 12.03 | 4.4 | 4.96 | 11.67 | 0.89 | 0.613420 |
| 2 | 38.17 | not given | not given | 5.7 | 2.8 | 6.56 | 12.05 | 6.85 | 0.608857 |
| 3 | 43.13 | 2 | 20.4 | 0.93 | 0.97 | 8.45 | 11.88 | 11.73 | 0.611613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.349 | 5.31 | 1.62299 / 58.2 | element 1 |
| 2 | -261.785 | 0.19 | air |  |
| 3 | 77.542 | 2.2 | 1.60311 / 60.6 | element 2 |
| 4 | 27.887 | 10.8 | air |  |
| 5 | -52.176 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | 68.068 | 6.19 | air |  |
| 7 | 118.172 | 2.49 | 1.834 / 37.2 | element 4 |
| 8 | -3983.315 | d8 | air |  |
| 9 | 92.714 | 3.9 | 1.834 / 37.2 | element 5 |
| 10 | -70.519 | 1.01 | air |  |
| 11 | -43.867 | 1.3 | 1.74077 / 27.8 | element 6 |
| 12 | -338.058 | d12 | air |  |
| 13 | 45.47 | 4.97 | 1.713 / 53.9 | element 7 |
| 14 | -96.933 | 4.53 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 54.871 | 1.1 | 1.51823 / 58.9 | element 8 |
| 17 | 23.723 | d17 | air |  |
| 18 | -18.008 | 1.5 | 1.76182 / 26.5 | element 9 |
| 19 | 124.892 | 8.4 | 1.51633 / 64.1 | element 10 |
| 20 | -24.775 | 0.19 | air |  |
| 21 | -162.271 | 5.63 | 1.6968 / 55.5 | element 11 |
| 22 | -37.421 | d22 | air |  |
| 23 | 62.739 | 6.63 | 1.7859 / 44.2 | element 12 |
| 24 | -217.192 | 15 | air |  |
| 25 | infinity | 32 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.17 | mm | 0.133 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 38.17 | mm | 0.153 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 43.13 | mm | 0.173 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The first position prints its focal length once more, with more digits: 33.17296 mm.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  0.613, 0.609 and 0.612 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
