# Zoom projection lens, 12 elements, 34.08 to 42.6 mm, f/2.02 to 2.16

- lens: US6137638A/embodiment-3
- source: US6137638A
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.08 to 42.6
- f_number: 2.02 to 2.16
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projection zoom lens system and
projector apparatus". It has 12 elements with spherical surfaces only. The focal length is 34.08 to
42.6 mm at f/2.02 to 2.16, with a half field of 25.8 degrees. The table gives 3 positions.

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
| 1 | 34.08 | 2.02 | 25.8 | 33.093 | 1.984 | 9.472 | 8.238 |
| 2 | 38.1 | 2.07 | not given | 26.54 | 8.737 | 11.604 | 5.906 |
| 3 | 42.6 | 2.16 | not given | 20.268 | 14.001 | 14.53 | 3.988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.712 | 2.3 | 1.58144 / 40.9 | element 1 |
| 2 | 29.496 | 8 | air |  |
| 3 | 314.14 | 2.5 | 1.48749 / 70.4 | element 2 |
| 4 | 28.326 | 7.1 | 1.7725 / 49.6 | element 3 |
| 5 | 50.709 | d5 | air |  |
| 6 | 72.203 | 6.9 | 1.757 / 47.7 | element 4 |
| 7 | -60.884 | 2.1 | 1.84666 / 23.8 | element 5 |
| 8 | -150.597 | d8 | air |  |
| 9 | 75.13 | 3.9 | 1.7725 / 49.6 | element 6 |
| 10 | -264.501 | 5.1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -48.935 | 2.1 | 1.56732 / 42.8 | element 7 |
| 13 | 21.718 | 4 | 1.84666 / 23.8 | element 8 |
| 14 | 40.248 | d14 | air |  |
| 15 | -94.253 | 2.3 | 1.84666 / 23.8 | element 9 |
| 16 | 30.786 | 11.3 | 1.58913 / 61.3 | element 10 |
| 17 | -42.271 | 0.2 | air |  |
| 18 | 107.426 | 5.5 | 1.62041 / 60.3 | element 11 |
| 19 | -117.494 | 0.2 | air |  |
| 20 | 49.245 | 6.3 | 1.65844 / 50.9 | element 12 |
| 21 | 455.328 | 5 | air |  |
| 22 | infinity | 30 | 1.5168 / 64.2 |  |
| 23 | infinity | 6.46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.08 | mm | 0.136 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 38.1 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 42.6 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the spaces are for an image 3 m in front of the lens. With that distance the
  calculated image of position 1 is at the printed place within 0.002 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
