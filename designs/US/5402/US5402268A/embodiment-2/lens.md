# Telephoto lens, 13 elements, 200 mm, f/4

- lens: US5402268A/embodiment-2
- source: US5402268A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.17
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Telephoto lens system allowing short-distance
photographing operation". It has 13 elements with spherical surfaces only. The focal length is 200
mm at f/4, with a half field of 6.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 575.68 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.165 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.515 | 2.5 | 1.80384 / 33.9 | element 1 |
| 2 | 95.411 | 7 | 1.49782 / 82.6 | element 2 |
| 3 | -215.817 | 0.3 | air |  |
| 4 | 72.028 | 6 | 1.49782 / 82.6 | element 3 |
| 5 | 515.631 | 1 | air |  |
| 6 | 82.825 | 2.5 | 1.86994 / 39.8 | element 4 |
| 7 | 39.674 | 8 | 1.6968 / 55.6 | element 5 |
| 8 | 229.416 | 5.99 | air |  |
| 9 | 118.583 | 2 | 1.6172 / 54 | element 6 |
| 10 | 29.047 | 5 | 1.80384 / 33.9 | element 7 |
| 11 | 57.872 | 4 | air |  |
| 12 | -123.385 | 4 | 1.80384 / 33.9 | element 8 |
| 13 | -62.418 | 3 | 1.64 / 60 | element 9 |
| 14 | 46.398 | 39.63 | air |  |
| 15 | -17676.956 | 2 | 1.6727 / 32.2 | element 10 |
| 16 | 87.569 | 6 | 1.603 / 65.4 | element 11 |
| 17 | -56.202 | 41.5 | air |  |
| 18 | -61.913 | 2.5 | 1.7481 / 52.3 | element 12 |
| 19 | 7559.136 | 0.4 | air |  |
| 20 | 111.209 | 6 | 1.53172 / 49 | element 13 |
| 21 | -121.521 | 170.516 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 70.5371 | mm | 0.282 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.
