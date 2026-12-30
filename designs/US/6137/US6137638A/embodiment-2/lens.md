# Zoom projection lens, 12 elements, 34.082 to 42.602 mm, f/2.02 to 2.38

- lens: US6137638A/embodiment-2
- source: US6137638A
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.082 to 42.602
- f_number: 2.02 to 2.38
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projection zoom lens system and
projector apparatus". It has 12 elements with spherical surfaces only. The focal length is 34.082 to
42.602 mm at f/2.02 to 2.38, with a half field of 25.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 34.082 | 2.02 | 25.8 | 10.994 | 9.553 | 9.246 | 8.357 |
| 2 | 38.097 | 2.19 | not given | 7.139 | 11.756 | 13.503 | 5.752 |
| 3 | 42.602 | 2.38 | not given | 3.93 | 12.137 | 18.241 | 3.843 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.977 | 2.3 | 1.717 / 48 | element 1 |
| 2 | 27.143 | 7.2 | air |  |
| 3 | -356.519 | 2.5 | 1.68893 / 31.2 | element 2 |
| 4 | 26.022 | 6.5 | 1.84666 / 23.8 | element 3 |
| 5 | 53.913 | d5 | air |  |
| 6 | 69.191 | 11.5 | 1.8061 / 33.3 | element 4 |
| 7 | -25.615 | 2.1 | 1.84666 / 23.8 | element 5 |
| 8 | -114.678 | d8 | air |  |
| 9 | 51.028 | 5.7 | 1.6968 / 55.5 | element 6 |
| 10 | -101.641 | 5.1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -36.011 | 2.1 | 1.51742 / 52.2 | element 7 |
| 13 | 26.34 | 3.4 | 1.84666 / 23.8 | element 8 |
| 14 | 38.609 | d14 | air |  |
| 15 | -151.707 | 2.3 | 1.84666 / 23.8 | element 9 |
| 16 | 35.123 | 11.1 | 1.58913 / 61.3 | element 10 |
| 17 | -43.939 | 0.2 | air |  |
| 18 | 108.685 | 5.7 | 1.62041 / 60.3 | element 11 |
| 19 | -110.134 | 0.2 | air |  |
| 20 | 48.158 | 6.4 | 1.6228 / 56.9 | element 12 |
| 21 | 347.812 | 5 | air |  |
| 22 | infinity | 30 | 1.5168 / 64.2 |  |
| 23 | infinity | 6.534 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.082 | mm | 0.136 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 38.097 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 42.602 | mm | 0.17 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the spaces are for an image 3 m in front of the lens. With that distance the
  calculated image of position 1 is at the printed place within 0.002 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
