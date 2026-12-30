# Camera lens, 7 elements, 85 mm, f/1.43

- lens: US5627686A/embodiment-1
- source: US5627686A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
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
system". It has 7 elements with spherical surfaces only. The focal length is 85 mm at f/1.43, with a
half field of 14.2 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 2.65 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d2 | d6 | d14 |
|---|---|---|---|---|
| 1 | infinity | 1 | 17 | 38.208912 |
| 2 | 2516.6 | 1.1732 | 13.3628 | 41.672912 |
| 3 | 737.29 | 1.5505 | 5.4428 | 49.215712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.7281 | 11.1 | 1.7481 / 52.28 | element 1 |
| 2 | 255.5724 | d2 | air |  |
| 3 | 41.6456 | 7.6 | 1.80218 / 44.69 | element 2 |
| 4 | 63.2919 | 4 | air |  |
| 5 | 147.1509 | 2.4 | 1.73038 / 25.48 | element 3 |
| 6 | 27.5278 | d6 | air |  |
| 7 | 54.0728 | 3.6 | 1.80454 / 39.61 | element 4 |
| 8 | 191.9587 | 5.3 | air |  |
| 9 | -47.881 | 2 | 1.69895 / 30.05 | element 5 |
| 10 | 70.7529 | 3.3 | air |  |
| 11 | -75.9563 | 9.9 | 1.80218 / 44.69 | element 6 |
| 12 | -52.8729 | 0.2 | air |  |
| 13 | 88.9017 | 7.1 | 1.80218 / 44.69 | element 7 |
| 14 | -82.5631 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.21 | mm | 0.153 | printed | lens table of Embodiment 1 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 41.6729 | mm | 0.17 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.0333 |  | 0.0006 | printed | lens table of Embodiment 1 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 49.2157 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -0.1128 |  | 0.0011 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 2, 6 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 2629.27 and 850 mm. The object
  distance from surface 1 follows from it.
- Stop: the text puts it behind the first lens of the third lens unit.
