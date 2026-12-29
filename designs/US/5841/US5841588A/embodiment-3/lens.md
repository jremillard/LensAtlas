# Zoom lens, 12 elements, 82.195 to 196 mm, f/4.64 to 5.79

- lens: US5841588A/embodiment-3
- source: US5841588A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82.195 to 196
- f_number: 4.64 to 5.79
- half_field_deg: 14.75 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction means".
It has 12 elements with spherical surfaces only. The focal length is 82.195 to 196 mm at f/4.64 to
5.79, with a half field of 14.75 to 6.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.195 | 4.64 | 14.75 | 3.02744 | 2.66182 | 24.14781 | 24.09037 | 41.791147 |
| 2 | 196 | 5.79 | 6.3 | 40.55186 | 8.23079 | 3.01538 | 2.12941 | 79.316163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.7137 | 2.2 | 1.860741 / 23.01 | element 1 |
| 2 | 42.873 | 1.2 | air |  |
| 3 | 44.9698 | 6.2 | 1.60311 / 60.64 | element 2 |
| 4 | -291.1748 | d4 | air |  |
| 5 | -43.7931 | 1.4 | 1.772789 / 49.45 | element 3 |
| 6 | 141.7791 | 2.6 | 1.804581 / 25.5 | element 4 |
| 7 | -76.2257 | d7 | air |  |
| 8 | -149.6697 | 1.5 | 1.64 / 60.03 | element 5 |
| 9 | 73.7365 | d9 | air |  |
| 10 | infinity | 1.6 | air | stop |
| 11 | -116.9996 | 2.5 | 1.748099 / 52.3 | element 6 |
| 12 | -40.8348 | 0.5 | air |  |
| 13 | 93.9323 | 2.5 | 1.5168 / 64.1 | element 7 |
| 14 | -87.2012 | 1 | 1.749501 / 35.19 | element 8 |
| 15 | -808.5178 | 0.5 | air |  |
| 16 | 68.4515 | 3.8 | 1.5168 / 64.1 | element 9 |
| 17 | -39.8429 | 1.5 | 1.860741 / 23.01 | element 10 |
| 18 | -84.6755 | d18 | air |  |
| 19 | 1176.0839 | 2.5 | 1.784721 / 25.8 | element 11 |
| 20 | -52.3781 | 2.4 | air |  |
| 21 | -57.78 | 1.5 | 1.787971 / 47.47 | element 12 |
| 22 | 38.5397 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.195 | mm | 0.329 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.791 | mm | 0.167 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 79.3154 | mm | 0.317 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
