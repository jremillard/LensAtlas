# Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8

- lens: US9146386B2/example-4
- source: US9146386B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 107
- f_number: 4.3 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical element, zoom lens, optical apparatus,
method for manufacturing optical element and method for manufacturing zoom lens". It has 17 elements
with spherical surfaces only. The focal length is 30 to 107 mm at f/4.3 to 5.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d12 | d31 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30 | 4.3 | not given | 2.18046 | 1.36173 | 10.22924 | 14.27431 | 0.499773 |
| 2 | 60 | 4.8 | not given | 12.93514 | 2.36263 | 5.55622 | 18.55389 | 0.499578 |
| 3 | 107 | 5.8 | not given | 16.90794 | 1.36173 | 0.69846 | 27.87955 | 0.499018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.5887 | 2.5 | 1.51823 / 58.89 | element 1 |
| 2 | -125.6437 | 0.1 | air |  |
| 3 | 30.135 | 1.1 | 1.7847 / 26.3 | element 2 |
| 4 | 20.1659 | 4.4 | 1.49782 / 82.56 | element 3 |
| 5 | 774.6747 | d5 | air |  |
| 6 | -139.0822 | 1 | 1.741 / 52.67 | element 4 |
| 7 | 23.4929 | d7 | air |  |
| 8 | -37.1938 | 1 | 1.741 / 52.67 | element 5 |
| 9 | 13.3906 | 2.2 | 1.84666 / 23.78 | element 6 |
| 10 | -5477.8456 | 1.2 | air |  |
| 11 | -19.5048 | 1 | 1.741 / 52.67 | element 7 |
| 12 | -523.1128 | d12 | air |  |
| 13 | infinity | 1.42558 | air | stop |
| 14 | 64.7705 | 1.9 | 1.5168 / 64.12 | element 8 |
| 15 | -26.6175 | 3.85828 | air |  |
| 16 | 29.3621 | 3.465 | 1.49782 / 82.56 | element 9 |
| 17 | -15.1957 | 1.1 | 1.801 / 34.96 | element 10 |
| 18 | -62.0277 | 0.1 | air |  |
| 19 | 13.2921 | 3 | 1.51742 / 52.32 | element 11 |
| 20 | -105.3128 | 2 | air |  |
| 21 | -155.6218 | 1.1 | 1.84666 / 23.78 | element 12 |
| 22 | 30.9418 | 2.1 | 1.48749 / 70.45 | element 13 |
| 23 | -75.8545 | 2.5029 | air |  |
| 24 | 106.3359 | 2 | 1.80518 / 25.43 | element 14 |
| 25 | -15.0924 | 0.5 | 1.8044 / 39.57 | element 15 |
| 26 | 15.0522 | 1.4 | air |  |
| 27 | infinity | 2.0046 | air |  |
| 28 | 21.252 | 2.1 | 1.64769 / 33.79 | element 16 |
| 29 | -26.3195 | 1.1 | air |  |
| 30 | -10.1531 | 1 | 1.795 / 45.3 | element 17 |
| 31 | -24.9104 | d31 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 33 | infinity | 4.6 | air |  |
| 34 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 35 | infinity | 0.3 | air |  |
| 36 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0535 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
