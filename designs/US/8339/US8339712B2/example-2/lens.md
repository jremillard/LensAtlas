# Zoom lens, 17 elements, 81.6 to 392 mm, f/4.5 to 5.7

- lens: US8339712B2/example-2
- source: US8339712B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: 4.5 to 5.7
- half_field_deg: 15 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus with the same, and method for manufacturing variable magnification optical system". It has
17 elements with spherical surfaces only. The focal length is 81.6 to 392 mm at f/4.5 to 5.7, with a
half field of 15 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.5 | 15 | 5.06 | 68.13 | 4.01 | 33.56 | 8.64 | 55.107133 |
| 2 | 200 | 5.3 | 6 | 33.52 | 30.12 | 13.56 | 19.09 | 9.93 | 68.209463 |
| 3 | 392 | 5.7 | 3.05 | 48.02 | 2 | 27.18 | 14.38 | 2 | 80.688625 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.342 | 2.5 | 1.834 / 37.2 | element 1 |
| 2 | 72.5123 | 10 | 1.49782 / 82.6 | element 2 |
| 3 | -1130.3971 | 0.2 | air |  |
| 4 | 76.7793 | 9 | 1.49782 / 82.6 | element 3 |
| 5 | -564.6225 | d5 | air |  |
| 6 | 150.6303 | 4.8 | 1.78472 / 25.7 | element 4 |
| 7 | -72.8111 | 1.8 | 1.8044 / 39.6 | element 5 |
| 8 | 148.0147 | 4 | air |  |
| 9 | -185.3431 | 1.7 | 1.64 / 60.1 | element 6 |
| 10 | 35.8292 | 3.5 | 1.72825 / 28.5 | element 7 |
| 11 | 58.6915 | 5.2 | air |  |
| 12 | -92.7368 | 2 | 1.795 / 45.3 | element 8 |
| 13 | 259.1229 | d13 | air |  |
| 14 | 68.1244 | 5.5 | 1.5168 / 64.1 | element 9 |
| 15 | -84.3298 | 0.2 | air |  |
| 16 | 58.5569 | 6 | 1.5168 / 64.1 | element 10 |
| 17 | -152.0505 | 2 | 1.80518 / 25.4 | element 11 |
| 18 | 182.6148 | d18 | air |  |
| 19 | -68.4161 | 2 | 1.48749 / 70.5 | element 12 |
| 20 | -135.8811 | 2 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 130.6828 | 4 | 1.48749 / 70.5 | element 13 |
| 23 | -102.4704 | 0.1 | air |  |
| 24 | 49.4879 | 6 | 1.48749 / 70.5 | element 14 |
| 25 | -42.8452 | 1.2 | 1.834 / 37.2 | element 15 |
| 26 | -274.1828 | d26 | air |  |
| 27 | -886.3949 | 3.7 | 1.80518 / 25.4 | element 16 |
| 28 | -27.4569 | 1.1 | 1.795 / 45.3 | element 17 |
| 29 | 41.0844 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.13 | mm | 0.221 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 68.31 | mm | 0.273 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.94 | mm | 0.324 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
