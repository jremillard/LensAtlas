# Zoom projection lens, 11 elements, 48.1 to 72 mm, f/2.3 to 2.9

- lens: US6075653A/lens-table-1
- source: US6075653A
- example: Lens table 1, in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 48.1 to 72
- f_number: 2.3 to 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projecting zoom lens system and
projector apparatus". It has 11 elements with spherical surfaces only. The focal length is 48.1 to
72 mm at f/2.3 to 2.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 2400 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d4 | d10 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 2400 | 48.1 | 2.3 | 11.776 | 15.949 | 10.621 | 17.474091 |
| 2 | 2400 | 60 | 2.6 | 6.186 | 24.245 | 7.916 | 17.715171 |
| 3 | 2400 | 72 | 2.9 | 2.4 | 33.206 | 2.741 | 17.337429 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.265 | 2 | 1.5168 / 64.2 | element 1 |
| 2 | 31.767 | 15.6 | air |  |
| 3 | -52.063 | 2 | 1.48749 / 70.44 | element 2 |
| 4 | 90.295 | d4 | air |  |
| 5 | 92.38 | 5.7 | 1.7725 / 49.62 | element 3 |
| 6 | -91.408 | 0.2 | air |  |
| 7 | 58.922 | 7.9 | 1.7725 / 49.62 | element 4 |
| 8 | -44.426 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -131.248 | 0.2 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -46.807 | 2 | 1.7995 / 42.34 | element 6 |
| 12 | 24.004 | 6.7 | 1.80518 / 25.46 | element 7 |
| 13 | 134.282 | d13 | air |  |
| 14 | -165.57 | 2 | 1.84666 / 23.78 | element 8 |
| 15 | 46.19 | 11.6 | 1.48749 / 70.44 | element 9 |
| 16 | -43.896 | 4.5 | air |  |
| 17 | -1183.466 | 6 | 1.62299 / 58.12 | element 10 |
| 18 | -85.67 | 0.2 | air |  |
| 19 | 66.409 | 10.1 | 1.62299 / 58.12 | element 11 |
| 20 | -234.45 | 0 | air |  |
| 21 | infinity | 44 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.1 | mm | 0.192 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.5 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: the text says that the picture is 2.4 m from the front end of the lens in all
  embodiments.
- The table prints no distance between the lens and the prism behind it. It is set to 0. The focal
  length does not depend on it.
