# Zoom lens, 22 elements, 9.5 to 133 mm, f/1.9

- lens: US5760967A/example-2
- source: US5760967A
- example: Example 2, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 133
- f_number: 1.9
- half_field_deg: 30.05 to 2.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 22 elements with spherical
surfaces only. The focal length is 9.5 to 133 mm at f/1.9, with a half field of 30.05 to 2.37
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d20 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 1.9 | 30.05 | 2.6 | 50.76 | 4 | 10.017196 |
| 2 | 30.04 | 1.9 | not given | 34.38 | 14.61 | 8.37 | 10.024726 |
| 3 | 133 | 1.9 | 2.37 | 53.98 | 2.21 | 1.17 | 10.002863 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -232.61 | 2.5 | 1.81264 / 25.4 | element 1 |
| 2 | 234.08 | 8.73 | air |  |
| 3 | -553 | 8.31 | 1.43496 / 95.1 | element 2 |
| 4 | -126.13 | 12.02 | air |  |
| 5 | 244.28 | 12.39 | 1.49845 / 81.6 | element 3 |
| 6 | -147.31 | 0.15 | air |  |
| 7 | 86.2 | 11.67 | 1.49845 / 81.6 | element 4 |
| 8 | 2257.02 | 0.5 | air |  |
| 9 | 56.58 | 6.28 | 1.69979 / 55.5 | element 5 |
| 10 | 78.22 | d10 | air |  |
| 11 | 80.39 | 1 | 1.82017 / 46.6 | element 6 |
| 12 | 18.69 | 4.14 | air |  |
| 13 | -238.72 | 0.8 | 1.80811 / 46.6 | element 7 |
| 14 | 145.49 | 3.87 | air |  |
| 15 | -20.4 | 0.8 | 1.77621 / 49.6 | element 8 |
| 16 | 31.76 | 4.59 | 1.85501 / 23.9 | element 9 |
| 17 | -47.21 | d17 | air |  |
| 18 | -28.33 | 0.9 | 1.77621 / 49.6 | element 10 |
| 19 | 35.47 | 4.05 | 1.81265 / 25.4 | element 11 |
| 20 | -443.14 | d20 | air |  |
| 21 | infinity | 1.83 | air | stop |
| 22 | 255 | 5.26 | 1.67 / 48.3 | element 12 |
| 23 | -32.99 | 0.1 | air |  |
| 24 | 74.08 | 6.99 | 1.51678 / 54.7 | element 13 |
| 25 | -25.63 | 1.4 | 1.82017 / 46.6 | element 14 |
| 26 | -321.97 | 0.1 | air |  |
| 27 | 50.07 | 7.25 | 1.58482 / 40.8 | element 15 |
| 28 | -29.92 | 1.5 | 1.82017 / 46.6 | element 16 |
| 29 | 133.07 | 14.6 | air |  |
| 30 | 296.81 | 6.78 | 1.51825 / 64.2 | element 17 |
| 31 | -34.6 | 0.15 | air |  |
| 32 | -198.34 | 1.5 | 1.83932 / 37.2 | element 18 |
| 33 | 32.91 | 6.67 | 1.48915 / 70.2 | element 19 |
| 34 | -107.26 | 0.15 | air |  |
| 35 | 72.63 | 8.42 | 1.51825 / 64.2 | element 20 |
| 36 | -26.85 | 1.4 | 1.83932 / 37.2 | element 21 |
| 37 | -101.49 | 0.15 | air |  |
| 38 | 69.95 | 6.28 | 1.48915 / 70.2 | element 22 |
| 39 | -56.3 | 3.4 | air |  |
| 40 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30.04 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 133 | mm | 0.532 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent says that the index is at the d line, but 14 of the 15 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and none fits the d line. For
  example, 1.43496 is the glass or plastic with 1.43385 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
