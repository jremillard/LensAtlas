# Projection zoom lens, 17 elements, 57.41 to 42.12 mm, f/2.5

- lens: US8976457B2/example-1
- source: US8976457B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.41 to 42.12
- f_number: 2.5
- half_field_deg: 19.1 to 25.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 57.41 to 42.12 mm at f/2.5, with a
half field of 19.1 to 25.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d18 | d20 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 57.41 | 2.5 | 19.1 | 60.564 | 24.971 | 4.024 | 93.997 | 0.663 |
| 2 | 49.296 | 2.5 | 22 | 66.382 | 65.153 | 2.88 | 49.14 | 0.204 |
| 3 | 42.12 | 2.5 | 25.6 | 71.937 | 104.584 | 4.024 | 3.01 | 0.544 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 180.162 | 9.128 | 1.5168 / 64.20 |  |
| 3 | 1210.918 | 1.25 | air |  |
| 4 | 150.311 | 8.42 | 1.58913 / 61.25 |  |
| 5 | 73.423 | 12.757 | air |  |
| 6 | 372.727 | 4.993 | 1.58913 / 61.25 |  |
| 7 | 90.09 | 14.635 | air |  |
| 8 | -169.593 | 4.465 | 1.497 / 81.61 |  |
| 9 | 106.607 | d9 | air |  |
| 10 | -1386.232 | 4.671 | 1.72342 / 37.99 |  |
| 11 | 128.687 | 2.336 | air |  |
| 12 | 135.484 | 16.692 | 1.6968 / 55.46 |  |
| 13 | -122.708 | 9.436 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -110.535 | 5.831 | 1.63854 / 55.45 |  |
| 16 | 195.596 | 3.296 | air |  |
| 17 | 304.843 | 9.182 | 1.497 / 81.61 |  |
| 18 | -147.467 | d18 | air |  |
| 19 | 222.663 | 10.544 | 1.497 / 81.61 |  |
| 20 | -123.032 | d20 | air |  |
| 21 | infinity | 4.772 | air | stop |
| 22 | -184.866 | 3.17 | 1.497 / 81.61 |  |
| 23 | 75.683 | 2.068 | air |  |
| 24 | 76.557 | 6.595 | 1.8061 / 40.73 |  |
| 25 | 3722.731 | 72.272 | air |  |
| 26 | -58.518 | 3.891 | 1.883 / 40.80 |  |
| 27 | 179.78 | 2.87 | air |  |
| 28 | 293.346 | 8.361 | 1.497 / 81.61 |  |
| 29 | -81.593 | 0.71 | air |  |
| 30 | 177.656 | 12.118 | 1.497 / 81.61 |  |
| 31 | -74.876 | 0.7 | air |  |
| 32 | 206.852 | 3.852 | 1.7859 / 43.93 |  |
| 33 | 78.076 | 3.248 | air |  |
| 34 | 91.808 | 9.704 | 1.497 / 81.61 |  |
| 35 | -343.98 | 0.7 | air |  |
| 36 | 134.131 | 7.381 | 1.497 / 81.61 |  |
| 37 | -412.318 | 19 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.41 | mm | 0.23 | printed | Table 1 |
| f_2 | focal length | position 2 | 49.296 | mm | 0.197 | printed | Table 1 |
| f_3 | focal length | position 3 | 42.12 | mm | 0.168 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
