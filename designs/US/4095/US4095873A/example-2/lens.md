# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4095873A/example-2
- source: US4095873A
- example: Example 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
retrofocus wide-angle photographic lens". It has 10 elements with spherical surfaces only. The focal
length is 100 mm at f/1.4, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.8295 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.595 | 41.024 | 1.618 / 63.4 | element 1 |
| 2 | 867.896 | 0.488 | air |  |
| 3 | 146.068 | 5.854 | 1.64 / 60.2 | element 2 |
| 4 | 70.405 | 43.805 | air |  |
| 5 | 164.917 | 5.854 | 1.618 / 63.4 | element 3 |
| 6 | 66.983 | 24.732 | air |  |
| 7 | infinity | 7.317 | 1.51633 / 64.1 | filter |
| 8 | infinity | 2.439 | air | filter |
| 9 | 497.78 | 9.756 | 1.72 / 50.2 | element 4 |
| 10 | 243.902 | 70.732 | 1.80518 / 25.4 | element 5 |
| 11 | -557.507 | 13.659 | air |  |
| 12 | 558.663 | 49.854 | 1.72916 / 54.7 | element 6 |
| 13 | -146.74 | 0.39 | air |  |
| 14 | -369.015 | 6.829 | 1.84666 / 23.9 | element 7 |
| 15 | 194.379 | 17.024 | air |  |
| 16 | -1876.346 | 5.81 | 1.84666 / 23.9 | element 8 |
| 17 | 539.834 | 29.512 | 1.6968 / 55.5 | element 9 |
| 18 | -166.635 | 0.488 | air |  |
| 19 | 340.673 | 26.439 | 1.7725 / 49.7 | element 10 |
| 20 | -375.661 | 178.161 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 178.161 | mm | 0.1 | printed | Example 2 in text.md |
| f_a | focal length of groups A and B | surfaces 1 to 6 | -117.288 | mm | 0.4 | printed | text.md, below the table: F_A.B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the C group and the D group; its exact place in this space is not
  printed.
- The lens is scaled to a focal length of 100 mm.
- The thicknesses d12 and d14 are missing in the text. d12 = 6.829 follows from the printed distance
  d_C.D = 151.220. d14 = 5.81 was calculated so that the focal length and the image distance come
  out as printed (100.00 and 178.16).
- Radius r18 is printed as +375.661 in the description and -375.661 in the claim. Used: -375.661.
- The table was read by an AI from the text of the patent and traced before it was taken.
