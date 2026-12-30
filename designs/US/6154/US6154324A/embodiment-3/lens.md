# Zoom lens, 9 elements, 123.03 to 108.05 mm, f/4 to 6.1

- lens: US6154324A/embodiment-3
- source: US6154324A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 123.03 to 108.05
- f_number: 4 to 6.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 9
elements with spherical surfaces only. The focal length is 123.03 to 108.05 mm at f/4 to 6.1. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 123.03 | 4 | not given | 1.5 | 2.5 | 76.022973 |
| 2 | 108.05 | 6.1 | not given | 19.6 | 39.3 | -18.03483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.621 | 5.97 | 1.7859 / 44.2 | element 1 |
| 2 | 153.735 | 4.86 | air |  |
| 3 | 32.213 | 6.43 | 1.618 / 63.4 | element 2 |
| 4 | 60.988 | 2.1 | 1.54072 / 47.2 | element 3 |
| 5 | 20.382 | 17.18 | air |  |
| 6 | -1199.234 | 3.6 | 1.48749 / 70.2 | element 4 |
| 7 | -45.774 | 3.4 | air |  |
| 8 | -24.451 | 3.72 | 1.64769 / 33.8 | element 5 |
| 9 | -510.512 | 8.03 | 1.734 / 51.5 | element 6 |
| 10 | -28.532 | d10 | air |  |
| 11 | infinity | d11 | air | stop in the patent, stop |
| 12 | 290.697 | 2.1 | 1.77541 / 38.6 | 11 in the patent, element 7 |
| 13 | 64.359 | 2.12 | air | 12 in the patent |
| 14 | 251.965 | 2.3 | 1.68809 / 56.8 | 13 in the patent, element 8 |
| 15 | 91.422 | 15.54 | air | 14 in the patent |
| 16 | 97.418 | 5 | 1.78913 / 39.1 | 15 in the patent, element 9 |
| 17 | -418.865 | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123.03 | mm | 0.492 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 76 | mm | 0.304 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 108.05 | mm | 0.432 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 90.01 | mm | 0.36 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated -18.0348). The
  patent means something else, or the number was misread.
