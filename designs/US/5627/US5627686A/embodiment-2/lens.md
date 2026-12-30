# Camera lens, 9 elements, 85 mm, f/1.43

- lens: US5627686A/embodiment-2
- source: US5627686A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large-aperture medium-range telephoto lens
system". It has 9 elements with spherical surfaces only. The focal length is 85 mm at f/1.43, with a
half field of 14.2 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 3.8 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d3 | d7 | d16 |
|---|---|---|---|---|
| 1 | infinity | 0.7516 | 16.998 | 38.19859 |
| 2 | 2515.9 | 1.4575 | 12.7627 | 41.72799 |
| 3 | 732.15 | 3.0041 | 3.4835 | 49.46069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4021 | 12.4 | 1.6935 / 53.76 | element 1 |
| 2 | -900.4057 | 3 | 1.75692 / 31.62 | element 2 |
| 3 | 363.1686 | d3 | air |  |
| 4 | 42.5483 | 5.2 | 1.80411 / 46.53 | element 3 |
| 5 | 70.2957 | 4.5 | air |  |
| 6 | 106.0933 | 2.4 | 1.71736 / 29.46 | element 4 |
| 7 | 31.1235 | d7 | air |  |
| 8 | 41.8779 | 4 | 1.80454 / 39.61 | element 5 |
| 9 | 107.7349 | 2.8 | air |  |
| 10 | -78.9278 | 2.2 | 1.64831 / 33.75 | element 6 |
| 11 | 40.555 | 7.6 | air |  |
| 12 | -89.3558 | 2 | 1.6727 / 32.17 | element 7 |
| 13 | 46.452 | 10.9 | 1.86994 / 39.81 | element 8 |
| 14 | -58.3778 | 0.2 | air |  |
| 15 | 73.6735 | 4.7 | 1.78797 / 47.47 | element 9 |
| 16 | 542.5546 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.2 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 41.728 | mm | 0.17 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.0333 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 49.4607 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.1132 |  | 0.0011 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 3, 7 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 2633.76 and 850 mm. The object
  distance from surface 1 follows from it.
- Stop: the text puts it behind the biconcave lens of the third lens unit.
