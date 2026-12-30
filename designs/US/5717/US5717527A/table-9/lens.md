# Zoom lens, 18 elements, 82.4 to 194 mm, f/4.35 to 5.81

- lens: US5717527A/table-9
- source: US5717527A
- example: Table 9, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 194
- f_number: 4.35 to 5.81
- half_field_deg: 14.7 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 82.4 to 194 mm at f/4.35 to 5.81, with a half field of 14.7 to
6.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d22 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.35 | 14.7 | 1.99577 | 2.00099 | 58.59474 | 54.017051 |
| 2 | 135 | 5.22 | 8.95 | 0.82666 | 18.55398 | 26.4058 | 69.651934 |
| 3 | 194 | 5.81 | 6.25 | 1.99584 | 30.93451 | 2.33063 | 81.344876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.6946 | 2.5 | 1.86074 / 23.01 | element 1 |
| 2 | 52.2106 | 4.4 | air |  |
| 3 | 123.9374 | 7.4 | 1.86074 / 23.01 | element 2 |
| 4 | -123.9374 | 2.5 | air |  |
| 5 | 1338.4617 | 1.8 | 1.6172 / 54.01 | element 3 |
| 6 | 55.4141 | 9.5 | air |  |
| 7 | -49.5438 | 1.8 | 1.80384 / 33.89 | element 4 |
| 8 | -202.7933 | 0.1 | air |  |
| 9 | 111.6994 | 4 | 1.69895 / 30.04 | element 5 |
| 10 | 2627.6977 | d10 | air |  |
| 11 | 192.3418 | 4.5 | 1.7481 / 52.3 | element 6 |
| 12 | -192.3418 | 0.1 | air |  |
| 13 | 146.354 | 1.8 | 1.78472 / 25.8 | element 7 |
| 14 | 50.833 | 6.4 | 1.64 / 60.03 | element 8 |
| 15 | -20243.61 | 0.1 | air |  |
| 16 | 64.975 | 4.1 | 1.48749 / 70.41 | element 9 |
| 17 | 137.1326 | d17 | air |  |
| 18 | 63.6793 | 1.6 | 1.80411 / 46.54 | element 10 |
| 19 | 31.2961 | 4.5 | 1.80458 / 25.5 | element 11 |
| 20 | 64.8973 | 2.9 | air |  |
| 21 | -151.6662 | 1.6 | 1.8041 / 46.54 | element 12 |
| 22 | 78.5544 | d22 | air |  |
| 23 | infinity | 1 | air | stop |
| 24 | 80.4808 | 4.5 | 1.6968 / 55.6 | element 13 |
| 25 | -80.4808 | 0.1 | air |  |
| 26 | 29.2569 | 11.8 | 1.48749 / 70.41 | element 14 |
| 27 | -52.5326 | 1.4 | 1.80384 / 33.89 | element 15 |
| 28 | 23.381 | 4.5 | 1.48749 / 70.41 | element 16 |
| 29 | 50.6888 | 15.4 | air |  |
| 30 | 121.1895 | 6.4 | 1.74077 / 27.63 | element 17 |
| 31 | -35.5712 | 5.2 | air |  |
| 32 | -29.7009 | 1.4 | 1.80411 / 46.54 | element 18 |
| 33 | 231.2567 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | lens table of Table 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.01785 | mm | 0.216 | printed | lens table of Table 9 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Table 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.6538 | mm | 0.279 | printed | lens table of Table 9 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Table 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.34843 | mm | 0.325 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
