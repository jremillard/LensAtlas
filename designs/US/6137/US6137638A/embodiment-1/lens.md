# Zoom projection lens, 12 elements, 34.08 to 42.6 mm, f/2.02 to 2.29

- lens: US6137638A/embodiment-1
- source: US6137638A
- example: Embodiment 1 (Lens Data No. 1), in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.08 to 42.6
- f_number: 2.02 to 2.29
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projection zoom lens system and
projector apparatus". It has 12 elements with spherical surfaces only. The focal length is 34.08 to
42.6 mm at f/2.02 to 2.29, with a half field of 25.8 degrees. The table gives 3 positions.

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
| 1 | 34.08 | 2.02 | 25.8 | 21.054 | 3.534 | 9.821 | 7.978 |
| 2 | 38.1 | 2.14 | not given | 15.562 | 8.162 | 13.153 | 5.51 |
| 3 | 42.6 | 2.29 | not given | 10.544 | 11.016 | 17.15 | 3.676 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.672 | 2.3 | 1.58913 / 61.3 | element 1 |
| 2 | 25.66 | 7.89 | air |  |
| 3 | -2206.735 | 2.5 | 1.56732 / 42.8 | element 2 |
| 4 | 25.634 | 7.4 | 1.7859 / 43.9 | element 3 |
| 5 | 62.369 | d5 | air |  |
| 6 | 75.157 | 7.4 | 1.8045 / 39.6 | element 4 |
| 7 | -45.376 | 2.1 | 1.84666 / 23.8 | element 5 |
| 8 | -188.221 | d8 | air |  |
| 9 | 69.446 | 4.3 | 1.7725 / 49.6 | element 6 |
| 10 | -145.46 | 5.1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -41.536 | 2.1 | 1.54814 / 45.8 | element 7 |
| 13 | 23.255 | 3.7 | 1.84666 / 23.8 | element 8 |
| 14 | 40.319 | d14 | air |  |
| 15 | -171.45 | 2.3 | 1.84666 / 23.8 | element 9 |
| 16 | 31.065 | 11.1 | 1.58913 / 61.3 | element 10 |
| 17 | -46.39 | 0.2 | air |  |
| 18 | 111.623 | 5.5 | 1.62041 / 60.3 | element 11 |
| 19 | -111.623 | 0.2 | air |  |
| 20 | 50.969 | 6.4 | 1.62299 / 58.1 | element 12 |
| 21 | 1567.768 | 5 | air |  |
| 22 | infinity | 30 | 1.5168 / 64.2 |  |
| 23 | infinity | 6.158 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.08 | mm | 0.136 | printed | lens table of Embodiment 1 (Lens Data No. 1) in text.md |
| f_2 | focal length | position 2 | 38.1 | mm | 0.152 | printed | lens table of Embodiment 1 (Lens Data No. 1) in text.md |
| f_3 | focal length | position 3 | 42.6 | mm | 0.17 | printed | lens table of Embodiment 1 (Lens Data No. 1) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the spaces are for an image 3 m in front of the lens. With that distance the
  calculated image of position 1 is at the printed place within 0.002 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
