# Zoom projection lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9

- lens: US6075653A/lens-table-6
- source: US6075653A
- example: Lens table 6, in text.md
- type: zoom projection lens
- elements: 13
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
projector apparatus". It has 13 elements with spherical surfaces only. The focal length is 48.1 to
72 mm at f/2.3 to 2.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 2400 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d6 | d12 | d15 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2400 | 48.1 | 2.3 | 13.422 | 4.412 | 5.836 | 13.681 | 17.621376 |
| 2 | 2400 | 60 | 2.6 | 7.111 | 14.912 | 3.843 | 11.503 | 17.684729 |
| 3 | 2400 | 72 | 2.9 | 2.398 | 23.191 | 4.47 | 7.311 | 17.500718 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.01 | 5 | 1.7552 / 27.53 | element 1 |
| 2 | -180.92 | 0.2 | air |  |
| 3 | 68.515 | 2 | 1.48749 / 70.44 | element 2 |
| 4 | 22.668 | 9.7 | air |  |
| 5 | -32.561 | 2 | 1.65844 / 50.85 | element 3 |
| 6 | -384.936 | d6 | air |  |
| 7 | 63.594 | 9.1 | 1.717 / 47.98 | element 4 |
| 8 | -24.694 | 2.5 | 1.84666 / 23.78 | element 5 |
| 9 | -62.012 | 4.6 | air |  |
| 10 | 85.31 | 4.6 | 1.7859 / 43.93 | element 6 |
| 11 | -140.529 | 0.2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -103.362 | 5 | 1.84666 / 23.78 | element 7 |
| 14 | -29.53 | 2 | 1.60342 / 38.01 | element 8 |
| 15 | -168.539 | d15 | air |  |
| 16 | -31.396 | 2 | 1.58144 / 40.89 | element 9 |
| 17 | 122.715 | d17 | air |  |
| 18 | -94.312 | 2 | 1.84666 / 23.78 | element 10 |
| 19 | 46.069 | 11.3 | 1.48749 / 70.44 | element 11 |
| 20 | -47.449 | 1 | air |  |
| 21 | -282.025 | 5.2 | 1.62041 / 60.34 | element 12 |
| 22 | -81.646 | 0.2 | air |  |
| 23 | 72.568 | 10.8 | 1.72342 / 37.99 | element 13 |
| 24 | -130.034 | 0 | air |  |
| 25 | infinity | 44 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.1 | mm | 0.192 | printed | lens table of Lens table 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Lens table 6 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.5 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: the text says that the picture is 2.4 m from the front end of the lens in all
  embodiments.
- The table prints no distance between the lens and the prism behind it. It is set to 0. The focal
  length does not depend on it.
