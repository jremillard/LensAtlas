# Camera lens, 6 elements, 100 mm, f/4

- lens: US6181487B1/embodiment-1
- source: US6181487B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 23.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9.3 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.514 | 4.4 | 1.72 / 43.7 | element 1 |
| 2 | 95.93 | 0.2 | air |  |
| 3 | 25.072 | 4.8 | 1.6779 / 55.3 | element 2 |
| 4 | 48.815 | 2.8 | 1.62004 / 36.3 | element 3 |
| 5 | 17.756 | 13.3 | air |  |
| 6 | -83.51 | 2.25 | 1.744 / 44.8 | element 4 |
| 7 | -43.482 | 3.45 | air |  |
| 8 | -28.607 | 9 | 1.74077 / 27.8 | element 5 |
| 9 | -169.022 | 10 | 1.72 / 43.7 | element 6 |
| 10 | -33.134 | 77.466736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 77.45 | mm | 0.31 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is 4.00 mm in front of the fourth lens.
