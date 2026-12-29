# Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6

- lens: US6822807B2/embodiment-1
- source: US6822807B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 86.85
- f_number: 4 to 6
- half_field_deg: 37.8 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 29.01 to 86.85 mm at f/4 to 6, with a half field of
37.8 to 13.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 29.01 | 4 | 37.8 | 2.76 | 15.14 | 3.05 | 37.971342 |
| 2 | 49.96 | 4.9 | 23 | 17.72 | 6.98 | 2.39 | 49.937129 |
| 3 | 86.85 | 6 | 13.7 | 33.9 | 1.14 | 1.93 | 64.437597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.441 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 46.414 | 0.57 | air |  |
| 3 | 50.556 | 6.52 | 1.7725 / 49.6 | element 2 |
| 4 | 1049.512 | d4 | air |  |
| 5 | 49.898 | 1.5 | 1.60311 / 60.7 | element 3 |
| 6 | 13.606 | 6.65 | air |  |
| 7 | -41.85 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | 29.265 | 0.43 | air |  |
| 9 | 23.708 | 3.06 | 1.78472 / 25.7 | element 5 |
| 10 | 508.786 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 15.054 | 3.63 | 1.6516 / 58.5 | element 6 |
| 13 | -109.302 | 1.98 | air |  |
| 14 | -15.733 | 1.5 | 1.80518 / 25.4 | element 7 |
| 15 | -102.508 | d15 | air |  |
| 16 | -193.197 | 4.5 | 1.60717 / 40.3 | element 8 |
| 17 | -15.378 | 1.54 | air |  |
| 18 | 48.844 | 3.38 | 1.48749 / 70.2 | element 9 |
| 19 | -32.787 | 2.55 | air |  |
| 20 | -11.961 | 1.6 | 1.83481 / 42.7 | element 10 |
| 21 | -26.336 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 49.96 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.99 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 86.85 | mm | 0.347 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.53 | mm | 0.258 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1 mm in front of surface 11 of the patent. It has its own row here, surface
  11, and the numbers of the surfaces behind it are one higher than in the patent. The space in
  front of it, d10, is 1 mm shorter than printed.
