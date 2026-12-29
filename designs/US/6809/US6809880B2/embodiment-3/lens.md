# Zoom lens, 10 elements, 29 to 87 mm, f/3.8 to 6

- lens: US6809880B2/embodiment-3
- source: US6809880B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87
- f_number: 3.8 to 6
- half_field_deg: 38.3 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 29 to 87 mm at f/3.8 to 6, with a half field of 38.3 to
13.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.8 | 38.3 | 35.01 | 2.505 | 10.22 | 36.67043 |
| 2 | 52.63 | 4.7 | 22.2 | 11.47 | 6.175 | 6.55 | 51.325733 |
| 3 | 87 | 6 | 13.7 | 0.8 | 10.945 | 1.78 | 70.356518 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.848 | 1.38 | 1.6968 / 55.5 | element 1 |
| 2 | 21.416 | 8.19 | air |  |
| 3 | 399.56 | 1.38 | 1.6968 / 55.5 | element 2 |
| 4 | 32.74 | 0.3 | air |  |
| 5 | 27.698 | 3.65 | 1.84666 / 23.8 | element 3 |
| 6 | 46.854 | d6 | air |  |
| 7 | 26.168 | 3.52 | 1.618 / 63.4 | element 4 |
| 8 | -60.336 | 0.1 | air |  |
| 9 | 28.788 | 3.46 | 1.65412 / 39.7 | element 5 |
| 10 | -26.12 | 1.3 | 1.80518 / 25.4 | element 6 |
| 11 | 50.494 | d11 | air |  |
| 12 | infinity | 1.495 | air | stop |
| 13 | -65.828 | 2.3 | 1.80518 / 25.4 | element 7 |
| 14 | -15 | 1.5 | 1.762 / 40.1 | element 8 |
| 15 | 49.879 | d15 | air |  |
| 16 | -226.089 | 2.97 | 1.7725 / 49.6 | element 9 |
| 17 | -20.875 | 1.02 | air |  |
| 18 | -14.696 | 1.3 | 1.80518 / 25.4 | element 10 |
| 19 | -22.192 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.69 | mm | 0.147 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 52.63 | mm | 0.211 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.36 | mm | 0.205 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.43 | mm | 0.282 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.495 mm in front of surface 12 of the patent. It has its own row here,
  surface 12, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d11, is 1.495 mm shorter than printed.
