# Zoom lens, 6 elements, 209.9 to 185.5 mm, f/6 to 5.4

- lens: US5600489A/embodiment-1
- source: US5600489A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 209.9 to 185.5
- f_number: 6 to 5.4
- half_field_deg: not given
- magnification: -1 to -2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Copying zoom lens system". It has 6 elements with
spherical surfaces only. The focal length is 209.9 to 185.5 mm at f/6 to 5.4. It is used at a
magnification of -1 to -2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 209.9 | 6 | not given | 414.5288 | -1 | 1.474 | 2.502 | 390.641 |
| 2 | 185.5 | 5.4 | not given | 528.9548 | -0.5 | 19.607 | 8.147 | 252.4426 |
| 3 | 185.5 | 5.4 | not given | 275.1045 | -2 | 6.8 | 21 | 506.2379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123.71 | 3.6 | 1.5407 / 47.2 | element 1 |
| 2 | -466.47 | d2 | air |  |
| 3 | 53.3 | 5.5 | 1.713 / 53.9 | element 2 |
| 4 | 95.59 | 0.3 | air |  |
| 5 | 55 | 5 | 1.713 / 53.9 | element 3 |
| 6 | 100 | 3.7 | air |  |
| 7 | 488.47 | 3 | 1.5927 / 35.5 | element 4 |
| 8 | 37.89 | 9.6 | air |  |
| 9 | 85.55 | 5.8 | 1.7495 / 50 | element 5 |
| 10 | -208.79 | 0 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 264.94 | 3.5 | 1.5174 / 52.2 | element 6 |
| 13 | 96.22 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 209.9 | mm | 0.84 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 185.5 | mm | 0.742 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 185.5 | mm | 0.742 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them.
