# Zoom lens, 12 elements, 85.5 to 191 mm, f/4.7 to 5.6

- lens: US5760968A/embodiment-2
- source: US5760968A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 85.5 to 191
- f_number: 4.7 to 5.6
- half_field_deg: 14.5 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of focussing at close range". It
has 12 elements with spherical surfaces only. The focal length is 85.5 to 191 mm at f/4.7 to 5.6,
with a half field of 14.5 to 6.35 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 85.5 | 4.7 | 14.5 | 1.4053 | 21.6093 | 45.96686 |
| 2 | 191 | 5.6 | 6.35 | 33.1577 | 5.5585 | 62.01772 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.8387 | 4 | 1.5168 / 64.12 | element 1 |
| 2 | 3064.5789 | 0.115 | air |  |
| 3 | 88.6525 | 2 | 1.80458 / 25.49 | element 2 |
| 4 | 50.6836 | 5 | 1.5168 / 64.12 | element 3 |
| 5 | -399.3308 | d5 | air |  |
| 6 | -140.8889 | 1.2 | 1.6968 / 55.6 | element 4 |
| 7 | 23.144 | 3.5 | 1.84666 / 23.82 | element 5 |
| 8 | 50.7877 | 13 | air |  |
| 9 | -45.695 | 1 | 1.6516 / 58.54 | element 6 |
| 10 | -996.6611 | d10 | air |  |
| 11 | 106.2788 | 5.175 | 1.50137 / 56.46 | element 7 |
| 12 | -48.1738 | 0.23 | air |  |
| 13 | 84.4967 | 6.095 | 1.5186 / 70.08 | element 8 |
| 14 | -36.835 | 1.61 | 1.7552 / 27.64 | element 9 |
| 15 | -642.3547 | 0.92 | air |  |
| 16 | 32.6932 | 4.14 | 1.713 / 53.97 | element 10 |
| 17 | 52.107 | 3.22 | air |  |
| 18 | infinity | 22.31 | air | stop |
| 19 | infinity | 20.7 | air |  |
| 20 | -18.896 | 2.415 | 1.76684 / 46.76 | element 11 |
| 21 | -53.3018 | 0.23 | air |  |
| 22 | -227.2534 | 3.22 | 1.72825 / 28.34 | element 12 |
| 23 | -37.5483 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85.5 | mm | 0.342 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 191 | mm | 0.764 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.9663 | mm | 0.184 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.0168 | mm | 0.248 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
