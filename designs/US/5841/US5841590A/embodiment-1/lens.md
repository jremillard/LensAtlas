# Camera lens, 8 elements, 105 to 112 mm, f/2.83

- lens: US5841590A/embodiment-1
- source: US5841590A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 105 to 112
- f_number: 2.83
- half_field_deg: 17.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Aberration controllable optical system". It has
8 elements with spherical surfaces only. The focal length is 105 to 112 mm at f/2.83, with a half
field of 17.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 105 | 2.83 | 17.86 | 4.20977 | 69.467604 |
| 2 | 94 | not given | not given | 8.14357 | 54.761916 |
| 3 | 112 | not given | not given | 2.19293 | 78.450878 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.3082 | 4 | 1.60311 / 60.64 | element 1 |
| 2 | -163.2324 | 0.1 | air |  |
| 3 | 33.0757 | 7 | 1.49782 / 82.52 | element 2 |
| 4 | 84.3311 | 2.3 | air |  |
| 5 | -282.0428 | 1.8 | 1.548139 / 45.87 | element 3 |
| 6 | 39.4465 | 6.6 | air |  |
| 7 | infinity | 6.5 | air | stop |
| 8 | -29.4505 | 1.8 | 1.61293 / 36.98 | element 4 |
| 9 | -223.1023 | 7.5 | 1.6935 / 53.75 | element 5 |
| 10 | -37.4314 | 0.1 | air |  |
| 11 | 392.7974 | 4.5 | 1.65844 / 50.84 | element 6 |
| 12 | -76.2736 | 6.2824 | air |  |
| 13 | -247.6209 | 5 | 1.723421 / 37.9 | element 7 |
| 14 | -52.9649 | d14 | air |  |
| 15 | -40.5667 | 2 | 1.61293 / 36.98 | element 8 |
| 16 | -1871.6154 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 69.46796 | mm | 0.278 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 94 | mm | 0.376 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.76221 | mm | 0.219 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 112 | mm | 0.448 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.45128 | mm | 0.314 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 14 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
- Position 1 is the normal one, the other two are the zoom positions of the table "during soft
  focusing and zooming".
