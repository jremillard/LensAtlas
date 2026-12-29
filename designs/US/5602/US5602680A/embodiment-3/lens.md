# Zoom projection lens, 10 elements, 90 to 34.2 mm, f/11 to 4.2

- lens: US5602680A/embodiment-3
- source: US5602680A
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 90 to 34.2
- f_number: 11 to 4.2
- half_field_deg: not given
- magnification: -0.1111 to -0.037
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Minolta Co., Ltd. from the patent "Finite conjugate distance zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 90 to 34.2 mm at f/11
to 4.2. It is used at a magnification of -0.1111 to -0.037. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 11 | not given | 957.913 | -0.1111 | 1 | 36.03 | -0.009496155 |
| 2 | 57.5 | 7 | not given | 991.1865 | -0.0625 | 11.52 | 15.79 | -0.09885147 |
| 3 | 34.2 | 4.2 | not given | 960.9225 | -0.03704 | 30.35 | 3.74 | -0.005637944 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.41 | 1.2 | 1.72 / 54.7 | element 1 |
| 2 | 178.4 | 0.85 | 1.7985 / 22.6 | element 2 |
| 3 | -446.62 | 0.45 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 71.47 | 3.92 | 1.5014 / 56.3 | element 3 |
| 6 | -87.91 | 0.3 | air |  |
| 7 | 17.82 | 7.8 | 1.4952 / 79.7 | element 4 |
| 8 | -163.34 | 0.23 | air |  |
| 9 | 16.3 | 6.5 | 1.4983 / 65.1 | element 5 |
| 10 | -37.88 | 1.52 | 1.9135 / 32.5 | element 6 |
| 11 | 14.36 | 2.68 | air |  |
| 12 | 30.85 | 6 | 1.6734 / 29.3 | element 7 |
| 13 | -12.05 | 1.58 | 1.9326 / 27.9 | element 8 |
| 14 | -40.12 | 6.34 | air |  |
| 15 | -14.76 | 1.99 | 1.7725 / 49.8 | element 9 |
| 16 | 89.95 | 2.4 | air |  |
| 17 | 74.66 | 5.68 | 1.6734 / 28.9 | element 10 |
| 18 | -44 | d18 | air |  |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 90 | mm | 0.36 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 57.5 | mm | 0.23 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 34.2 | mm | 0.137 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 1/9, 1/16 and 1/27 of the three positions but no object
  distance. The table starts at the screen, so the object of the table is the screen and the image
  is the microfilm. The object distance and the last thickness are calculated from the
  magnification.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 34.8798). One
  of the numbers of position 3 is a misprint.
