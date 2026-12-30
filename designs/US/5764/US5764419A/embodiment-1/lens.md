# Zoom projection lens, 14 elements, 106 to 214 mm

- lens: US5764419A/embodiment-1
- source: US5764419A
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 106 to 214
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nikon Corporation from the patent "Telecentric zoom lens". It has 14
elements with spherical surfaces only. The focal length is 106 to 214 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | d5 | d10 | d12 |
|---|---|---|---|---|---|
| 1 | 10000 | 106 | 3.43 | 40.92 | 3.3 |
| 2 | 10000 | 214 | 42.94 | 2.78 | 1.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.604 | 4 | 1.80518 / 25.44 | element 1 |
| 2 | 114.6 | 12.5 | 1.5168 / 64.11 | element 2 |
| 3 | -1845.349 | 0.2 | air |  |
| 4 | 101.182 | 11 | 1.5168 / 64.11 | element 3 |
| 5 | 1191.436 | d5 | air |  |
| 6 | 358.778 | 3 | 1.7725 / 49.64 | element 4 |
| 7 | 59.052 | 30 | air |  |
| 8 | -76.082 | 3 | 1.5891 / 61.17 | element 5 |
| 9 | 83.466 | 7 | 1.80518 / 25.44 | element 6 |
| 10 | -16832.776 | d10 | air |  |
| 11 | -139.625 | 2 | 1.5168 / 64.11 | element 7 |
| 12 | 466.177 | d12 | air |  |
| 13 | 215.18 | 5 | 1.6477 | element 8 |
| 14 | -110.333 | 0.2 | air |  |
| 15 | 40.69 | 7 | 1.5407 / 47.22 | element 9 |
| 16 | -290.06 | 3.2 | 1.8061 / 40.93 | element 10 |
| 17 | 44.492 | 122.3 | air |  |
| 18 | -1191.86 | 14 | 1.497 / 81.6 | element 11 |
| 19 | -130.847 | 0.2 | air |  |
| 20 | 555.052 | 16 | 1.497 / 81.6 | element 12 |
| 21 | -177.528 | 0.3 | air |  |
| 22 | 197.911 | 20 | 1.497 / 81.6 | element 13 |
| 23 | -197.898 | 4 | 1.7569 / 31.69 | element 14 |
| 24 | 554.833 | 20.9 | air |  |
| 25 | infinity | 110 | 1.5168 / 64.11 |  |
| 26 | infinity | 185 | 1.5152 / 35.29 |  |
| 27 | infinity | 23.816 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 106 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 214 | mm | 0.856 | printed | lens table of Embodiment 1 in text.md |
| image_1 | distance from the last surface to the image | position 1 | 23.816 | mm | 0.095 | printed | lens table of Embodiment 1 in text.md |
| image_2 | distance from the last surface to the image | position 2 | 23.816 | mm | 0.095 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it at the front focus of the fourth and fifth lens groups together. From the
  table this is 0.04 mm in front of surface 13.
- The table is for a screen 10 m away: with it the image lies at the printed 23.816 mm at both ends.
- The light runs from the screen to the picture tube in this table, against the direction in the
  projector.
- The Abbe number of element 8 is printed as "33.&3". Taken as 33.83; embodiment 2 prints 33.85 for
  the same index.
