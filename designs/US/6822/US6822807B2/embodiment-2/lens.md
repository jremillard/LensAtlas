# Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6

- lens: US6822807B2/embodiment-2
- source: US6822807B2
- example: Embodiment 2, in text.md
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
| 1 | 29.01 | 4 | 37.8 | 2.8 | 15.37 | 3 | 37.95893 |
| 2 | 49.97 | 4.9 | 23 | 17.07 | 7 | 2.36 | 50.07283 |
| 3 | 86.85 | 6 | 13.7 | 33.75 | 1.14 | 1.89 | 63.824248 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.087 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 45.464 | 0.57 | air |  |
| 3 | 49.393 | 6.68 | 1.804 / 46.6 | element 2 |
| 4 | 1766.866 | d4 | air |  |
| 5 | 50.852 | 1.5 | 1.60311 / 60.7 | element 3 |
| 6 | 13.832 | 6.29 | air |  |
| 7 | -42.755 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | 28.447 | 0.58 | air |  |
| 9 | 23.737 | 3.07 | 1.78472 / 25.7 | element 5 |
| 10 | 434.312 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 15.164 | 3.59 | 1.6516 / 58.5 | element 6 |
| 13 | -136.567 | 1.62 | air |  |
| 14 | -15.895 | 1.5 | 1.80518 / 25.4 | element 7 |
| 15 | -90.593 | d15 | air |  |
| 16 | -156.795 | 4.5 | 1.60342 / 38 | element 8 |
| 17 | -15.589 | 1.93 | air |  |
| 18 | 48.033 | 3.82 | 1.48749 / 70.2 | element 9 |
| 19 | -37.169 | 2.79 | air |  |
| 20 | -11.857 | 1.6 | 1.834 / 37.2 | element 10 |
| 21 | -23.68 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.97 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.14 | mm | 0.201 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 86.85 | mm | 0.347 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.93 | mm | 0.256 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1 mm in front of surface 11 of the patent. It has its own row here, surface
  11, and the numbers of the surfaces behind it are one higher than in the patent. The space in
  front of it, d10, is 1 mm shorter than printed.
