# Zoom lens, 11 elements, 39 to 112 mm, f/4.2 to 8

- lens: US5606460A/table-2
- source: US5606460A
- example: Table 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 112
- f_number: 4.2 to 8
- half_field_deg: 29.2 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 39 to 112 mm at f/4.2 to 8, with a half field of 29.2 to 10.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.2 | 29.2 | 2.0053 | 3.8056 | 3.6014 | 15.1344 | 9.880532 |
| 2 | 83.5 | 6.8 | 14.2 | 11.543 | 5.0756 | 2.3314 | 4.8474 | 37.048962 |
| 3 | 112 | 8 | 10.7 | 15.3403 | 6.3456 | 1.0614 | 1.7994 | 50.652957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.6272 | 4 | 1.5186 / 69.98 | element 1 |
| 2 | -43.3114 | 1.2 | 1.86074 / 23.01 | element 2 |
| 3 | -79.8455 | d3 | air |  |
| 4 | -33.0774 | 1 | 1.77279 / 49.45 | element 3 |
| 5 | 16.5509 | 1 | air |  |
| 6 | 16.1209 | 2.6 | 1.7552 / 27.61 | element 4 |
| 7 | 425.618 | d7 | air |  |
| 8 | -31.2898 | 1 | 1.77279 / 49.45 | element 5 |
| 9 | -94.1417 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 229.3726 | 1.8 | 1.62041 / 60.14 | element 6 |
| 12 | -37.7064 | 0.1 | air |  |
| 13 | 29.2488 | 3.3 | 1.5186 / 69.98 | element 7 |
| 14 | -11.2452 | 1 | 1.80518 / 25.35 | element 8 |
| 15 | -20.944 | d15 | air |  |
| 16 | -99.2788 | 3 | 1.80518 / 25.35 | element 9 |
| 17 | -21.1513 | 0.6 | air |  |
| 18 | -31.5989 | 1 | 1.84042 / 43.35 | element 10 |
| 19 | -246.0545 | 4.2 | air |  |
| 20 | -13.5005 | 1.5 | 1.77279 / 49.45 | element 11 |
| 21 | -95.5859 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.8804 | mm | 0.0395 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 83.5 | mm | 0.334 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.5974 | mm | 0.21 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 112 | mm | 0.448 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.3467 | mm | 0.213 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 37.049),
  `bf_3` (calculated 50.653). The patent means something else, or the number was misread.
