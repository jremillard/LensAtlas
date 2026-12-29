# Zoom lens, 10 elements, 31.8 to 50 mm, f/4.8 to 4.5

- lens: US4474436A/example-2
- source: US4474436A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 31.8 to 50
- f_number: 4.8 to 4.5
- half_field_deg: 22.8 to 14.1
- wavelength_um: 0.5876
- reading: program
- magnification: -0.096 to -0.158

## Description

A zoom lens by Asahi Kogakukogyo Kabushiki Kaisha from the patent "Finite distance zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 31.8 to 50 mm at f/4.8
to 4.5, with a half field of 22.8 to 14.1 degrees, at a magnification of -0.096 to -0.158. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 31.8 | 4.8 | 22.8 | 297.11 | -0.096 | 47.4 | 40.889763 |
| 2 | 50 | 4.5 | 14.1 | 329.841 | -0.158 | 2.5 | 53.058807 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.453 | 4.7 | 1.72916 / 54.7 | element 1 |
| 2 | -586.153 | 3.5 | air |  |
| 3 | 231.351 | 2 | 1.8061 / 40.9 | element 2 |
| 4 | 57.901 | 5.55 | air |  |
| 5 | 125.015 | 2 | 1.8061 / 40.9 | element 3 |
| 6 | 32.615 | 8.29 | air |  |
| 7 | 37.023 | 4.5 | 1.80518 / 25.4 | element 4 |
| 8 | 65.481 | d8 | air |  |
| 9 | 23.846 | 2.7 | 1.8061 / 40.9 | element 5 |
| 10 | 69.437 | 0.1 | air |  |
| 11 | 17.262 | 2.7 | 1.7859 / 44.2 | element 6 |
| 12 | 57.94 | 1.24 | air |  |
| 13 | 783.996 | 1.33 | 1.7552 / 27.5 | element 7 |
| 14 | 13.093 | 5.85 | air |  |
| 15 | -81.149 | 1.2 | 1.74077 / 27.8 | element 8 |
| 16 | 124.36 | 3 | 1.72916 / 54.7 | element 9 |
| 17 | -41.7 | 0.2 | air |  |
| 18 | -159.466 | 2.5 | 1.8061 / 40.9 | element 10 |
| 19 | -47.81 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.8 | mm | 0.127 | printed | lens table of Example 2 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.096 |  | 0.00096 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.158 |  | 0.00158 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- A numerical aperture of 0.1.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent does not print the object distances. They were calculated from the printed distance
  from object to image, L = 436.76. The printed magnifications then follow.
