# Zoom lens, 11 elements, 102.42 to 290.07 mm, f/5 to 6

- lens: US6483649B2/embodiment-3
- source: US6483649B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.42 to 290.07
- f_number: 5 to 6
- half_field_deg: 11.8 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 102.42 to 290.07 mm at f/5 to 6, with a
half field of 11.8 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 102.42 | 5 | 11.8 | 12.204 | 21.654 | 48.492297 |
| 2 | 160 | 5.3 | 7.5 | 35.84 | 14.488 | 54.387946 |
| 3 | 290.07 | 6 | 4.2 | 55.25 | 1.9 | 66.451913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.347 | 5.197 | 1.58913 / 61.2 | element 1 |
| 2 | -478.578 | 0.15 | air |  |
| 3 | 83.061 | 1.9 | 1.80518 / 25.4 | element 2 |
| 4 | 54.464 | 0.07 | air |  |
| 5 | 54.468 | 6.7 | 1.48749 / 70.2 | element 3 |
| 6 | 210.447 | d6 | air |  |
| 7 | 1178.073 | 1.4 | 1.757 / 47.8 | element 4 |
| 8 | 18.519 | 5.156 | 1.80518 / 25.4 | element 5 |
| 9 | 54.712 | 2.874 | air |  |
| 10 | -53.204 | 1.3 | 1.816 / 46.6 | element 6 |
| 11 | 199.76 | d11 | air |  |
| 12 | infinity | 0.7 | air | stop in the patent, stop |
| 13 | 87.934 | 3.808 | 1.6516 / 58.5 | 12 in the patent, element 7 |
| 14 | -71.389 | 0.1 | air | 13 in the patent |
| 15 | 36.318 | 5.74 | 1.48749 / 70.2 | 14 in the patent, element 8 |
| 16 | -52.914 | 1.3 | 1.84666 / 23.8 | 15 in the patent, element 9 |
| 17 | -1241.163 | 45.164 | air | 16 in the patent |
| 18 | 72.009 | 2.412 | 1.78472 / 25.7 | 17 in the patent, element 10 |
| 19 | -341.737 | 5.289 | air | 18 in the patent |
| 20 | -31.146 | 1.2 | 1.804 / 46.6 | 19 in the patent, element 11 |
| 21 | -186.19 | d21 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.42 | mm | 0.41 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.49 | mm | 0.194 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.38 | mm | 0.218 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 290.07 | mm | 1.16 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.45 | mm | 0.266 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
