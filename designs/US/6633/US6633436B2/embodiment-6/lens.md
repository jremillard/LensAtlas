# Zoom projection lens, 12 elements, 28.72 to 37.33 mm, f/1.7 to 2

- lens: US6633436B2/embodiment-6
- source: US6633436B2
- example: Embodiment 6, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.72 to 37.33
- f_number: 1.7 to 2
- half_field_deg: 23.5 to 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Optical system, projection optical
system, image projection apparatus having it, and image pickup apparatus". It has 12 elements with
spherical surfaces only. The focal length is 28.72 to 37.33 mm at f/1.7 to 2, with a half field of
23.5 to 18.5 degrees. The table gives 3 positions.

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
| 1 | 28.72 | 1.7 | 23.5 | 7.63 | 7 | 4.63 | 9.61 | 0.5 | 2.081357 |
| 2 | 33.18 | not given | not given | 3.84 | 3.48 | 6.43 | 9.36 | 6.26 | 2.078257 |
| 3 | 37.33 | 2 | 18.5 | 1.25 | 0.56 | 8.27 | 8.41 | 10.88 | 2.080128 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.443 | 3.95 | 1.65844 / 50.9 | element 1 |
| 2 | -198.67 | 0.2 | air |  |
| 3 | 56.005 | 1.6 | 1.60311 / 60.6 | element 2 |
| 4 | 22.347 | 7.31 | air |  |
| 5 | -47.442 | 1.35 | 1.60311 / 60.6 | element 3 |
| 6 | 47.44 | 3.33 | air |  |
| 7 | 54.581 | 2.2 | 1.834 / 37.2 | element 4 |
| 8 | 148.252 | d8 | air |  |
| 9 | 178.059 | 2.75 | 1.834 / 37.2 | element 5 |
| 10 | -61.361 | 0.87 | air |  |
| 11 | -35.362 | 1.1 | 1.80518 / 25.4 | element 6 |
| 12 | -58.191 | d12 | air |  |
| 13 | 35.764 | 3.9 | 1.72 / 50.2 | element 7 |
| 14 | -136.966 | 3.07 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 246.837 | 0.95 | 1.51633 / 64.1 | element 8 |
| 17 | 25.711 | d17 | air |  |
| 18 | -18.152 | 1.3 | 1.80518 / 25.4 | element 9 |
| 19 | 59.405 | 7.55 | 1.62299 / 58.2 | element 10 |
| 20 | -23.278 | 0.2 | air |  |
| 21 | -1443.492 | 4.5 | 1.72 / 43.7 | element 11 |
| 22 | -43.052 | d22 | air |  |
| 23 | 56.559 | 5.15 | 1.7859 / 44.2 | element 12 |
| 24 | -226.806 | 7.47 | air |  |
| 25 | infinity | 41.5 | 1.62299 / 58.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.72 | mm | 0.115 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 33.18 | mm | 0.133 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 37.33 | mm | 0.149 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The first position prints its focal length once more, with more digits: 28.72134 mm.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  2.081, 2.078 and 2.080 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
