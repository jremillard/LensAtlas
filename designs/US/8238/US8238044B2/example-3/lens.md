# Camera lens, 16 elements, 198 mm, f/3.21

- lens: US8238044B2/example-3
- source: US8238044B2
- example: Example 3, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 198
- f_number: 3.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, imaging apparatus, and method for
manufacturing imaging lens". It has 16 elements with spherical surfaces only. The focal length is
198 mm at f/3.21. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | magnification | d11 | d16 | d17 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 198 | 3.21 | infinity | 0 | 9.72009 | 25.44056 | 27.52794 | 3.05288 | 41.2322 |
| 2 | not given | not given | 385.2619 | -0.5 | 19.44212 | 15.71854 | 12.21742 | 18.3634 | 41.26834 |
| 3 | not given | not given | 238.3779 | -1 | 30.03625 | 5.1244 | 1.81442 | 28.7664 | 41.23514 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.7596 | 9.3 | 1.696797 / 55.52 | element 1 |
| 2 | -731.2617 | 1 | air |  |
| 3 | 76.956 | 9.2 | 1.49782 / 82.52 | element 2 |
| 4 | 259.2427 | 4.2 | air |  |
| 5 | -301.5232 | 3.5 | 1.80384 / 33.89 | element 3 |
| 6 | 206.8971 | 0.1 | air |  |
| 7 | 118.7575 | 8.5 | 1.49782 / 82.52 | element 4 |
| 8 | -274.2081 | 0.1952 | air |  |
| 9 | 52.1747 | 3.5 | 1.794997 / 45.29 | element 5 |
| 10 | 31.0793 | 11.2 | 1.49782 / 82.52 | element 6 |
| 11 | 152.0694 | d11 | air |  |
| 12 | 388.1555 | 2.5 | 1.788001 / 47.38 | element 7 |
| 13 | 34.2544 | 4.3 | air |  |
| 14 | -296.4558 | 2.3 | 1.62041 / 60.29 | element 8 |
| 15 | 26.4313 | 5.5 | 1.75692 / 31.59 | element 9 |
| 16 | 96.9634 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -1970.5204 | 3.5 | 1.49782 / 82.52 | element 10 |
| 19 | -78.6469 | 0.5 | air |  |
| 20 | 50.2171 | 8 | 1.49782 / 82.52 | element 11 |
| 21 | -32.7001 | 1.8 | 1.80384 / 33.89 | element 12 |
| 22 | -56.212 | d22 | air |  |
| 23 | -106.7266 | 5 | 1.784723 / 25.68 | element 13 |
| 24 | -34.9543 | 1.8 | 1.63854 / 55.48 | element 14 |
| 25 | 35.7172 | 12.3237 | air |  |
| 26 | 45.5316 | 7 | 1.804 / 46.57 | element 15 |
| 27 | -1028.7209 | 0.5 | air |  |
| 28 | -1610.348 | 2 | 1.84666 / 23.78 | element 16 |
| 29 | 85.1001 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 198 | mm | 0.792 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
