# Zoom lens, 19 elements, 72 to 194 mm, f/4.1

- lens: US11378789B2/example-4
- source: US11378789B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 4.1
- half_field_deg: 16.75 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus,
and method for producing variable power optical system". It has 19 elements with spherical surfaces
only. The focal length is 72 to 194 mm at f/4.1, with a half field of 16.75 to 6.17 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.1 | 16.745 | 1.5 | 42.425 | 20.366 | 2.178 | 59.576051 |
| 2 | 135 | 4.1 | 8.875 | 28.601 | 15.324 | 18.953 | 3.591 | 59.579049 |
| 3 | 194 | 4.1 | 6.17 | 42.325 | 1.6 | 20.366 | 2.178 | 59.578947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.078 | 2 | 1.90265 / 35.72 | element 1 |
| 2 | 73.996 | 6.617 | 1.49782 / 82.57 | element 2 |
| 3 | -564.697 | 0.1 | air |  |
| 4 | 71.981 | 5.6 | 1.59319 / 67.9 | element 3 |
| 5 | 2343.373 | d5 | air |  |
| 6 | 47.782 | 1.8 | 1.788 / 47.35 | element 4 |
| 7 | 25.884 | 7.135 | air |  |
| 8 | -108.971 | 1.5 | 1.49782 / 82.57 | element 5 |
| 9 | 63.887 | 0.1 | air |  |
| 10 | 37.944 | 3.083 | 1.84666 / 23.78 | element 6 |
| 11 | 78.524 | 5.319 | air |  |
| 12 | -44.727 | 1.5 | 1.49782 / 82.57 | element 7 |
| 13 | -281.406 | d13 | air |  |
| 14 | 144.229 | 4.021 | 1.83481 / 42.73 | element 8 |
| 15 | -111.276 | 2.973 | air |  |
| 16 | 51.013 | 4.926 | 1.49782 / 82.57 | element 9 |
| 17 | -67.533 | 1.5 | 1.90265 / 35.72 | element 10 |
| 18 | 460.289 | 1.693 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 65.537 | 1.5 | 1.85 / 27.03 | element 11 |
| 21 | 29.987 | 4.817 | 1.49782 / 82.57 | element 12 |
| 22 | -80.046 | 0.1 | air |  |
| 23 | 39.393 | 3.001 | 1.804 / 46.6 | element 13 |
| 24 | 193.758 | d24 | air |  |
| 25 | 433.935 | 1.2 | 1.6779 / 55.35 | element 14 |
| 26 | 31.976 | 5.081 | air |  |
| 27 | -69.618 | 3 | 1.84666 / 23.78 | element 15 |
| 28 | -24.786 | 1.2 | 1.65844 / 50.83 | element 16 |
| 29 | 50.83 | 1.188 | air |  |
| 30 | 1082.567 | 1.2 | 2.001 / 29.12 | element 17 |
| 31 | 75.612 | 3.92 | air |  |
| 32 | 211.114 | 3.326 | 1.59319 / 67.9 | element 18 |
| 33 | -65.646 | 7.655 | air |  |
| 34 | 56.787 | 4.218 | 1.59319 / 67.9 | element 19 |
| 35 | -1113.419 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.6 | mm | 0.238 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.6 | mm | 0.238 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.6 | mm | 0.238 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
