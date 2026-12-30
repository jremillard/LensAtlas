# Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8

- lens: US9146386B2/example-1
- source: US9146386B2
- example: Example 1, in text.md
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
- Field: image heights up to 8.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d31 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 30 | 4.3 | not given | 1.81805 | 10.60697 | 15.16379 | 0.499931 |
| 2 | 60 | 4.8 | not given | 12.56575 | 5.9402 | 19.43504 | 0.499798 |
| 3 | 107 | 5.8 | not given | 16.54552 | 1.07619 | 28.76907 | 0.499526 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.9987 | 2.5 | 1.5168 / 19.16 | element 1 |
| 2 | -98.0161 | 0.1 | air |  |
| 3 | 28.5522 | 1.1 | 1.7847 / 50.44 | element 2 |
| 4 | 19.4068 | 4.4 | 1.49782 / 14.95 | element 3 |
| 5 | 389.587 | d5 | air |  |
| 6 | 223.4423 | 1 | 1.741 / 23.59 | element 4 |
| 7 | 22.0105 | 1.1 | air |  |
| 8 | -51.8131 | 1 | 1.741 / 23.59 | element 5 |
| 9 | 11.7594 | 2.2 | 1.84666 / 56.14 | element 6 |
| 10 | 122.2362 | 1.2 | air |  |
| 11 | -16.791 | 1 | 1.741 / 23.59 | element 7 |
| 12 | -1136.5791 | d12 | air |  |
| 13 | infinity | 1.4 | air | stop |
| 14 | 73.3665 | 2 | 1.5168 / 19.16 | element 8 |
| 15 | -27.239 | 3.61101 | air |  |
| 16 | 29.6447 | 3.3 | 1.49782 / 14.95 | element 9 |
| 17 | -14.4744 | 1 | 1.801 / 36.97 | element 10 |
| 18 | -61.3016 | 0.1 | air |  |
| 19 | 13.315 | 2.9 | 1.51742 / 23.98 | element 11 |
| 20 | -157.6315 | 1.9 | air |  |
| 21 | 390.7053 | 1 | 1.84666 / 56.14 | element 12 |
| 22 | 27.4326 | 2 | 1.48749 / 17.31 | element 13 |
| 23 | -78.1115 | 2.7773 | air |  |
| 24 | 106.3359 | 2 | 1.80518 / 52.3 | element 14 |
| 25 | -15.0924 | 0.4904 | 1.8044 / 32.25 | element 15 |
| 26 | 15.0529 | 1.4 | air |  |
| 27 | infinity | 1.4924 | air |  |
| 28 | 22.199 | 2.1 | 1.64769 / 38.54 | element 16 |
| 29 | -26.2091 | 1.1 | air |  |
| 30 | -9.6432 | 1 | 1.795 / 27.82 | element 17 |
| 31 | -22.0307 | d31 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 19.16 |  |
| 33 | infinity | 4.6 | air |  |
| 34 | infinity | 1.87 | 1.5168 / 19.16 |  |
| 35 | infinity | 0.3 | air |  |
| 36 | infinity | 0.7 | 1.5168 / 19.16 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0535 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The Abbe number of the glass with index 1.5168 is printed as 19.16. Its usual value is 64.2, so
  this is probably a misprint. It is kept as printed.
