# Zoom lens, 9 elements, 32.2 to 50.2 mm, f/4.8 to 4.5

- lens: US4474436A/example-3
- source: US4474436A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 32.2 to 50.2
- f_number: 4.8 to 4.5
- half_field_deg: 22.6 to 13.9
- wavelength_um: 0.5876
- reading: program
- magnification: -0.096 to -0.158

## Description

A zoom lens by Asahi Kogakukogyo Kabushiki Kaisha from the patent "Finite distance zoom lens
system". It has 9 elements with spherical surfaces only. The focal length is 32.2 to 50.2 mm at
f/4.8 to 4.5, with a half field of 22.6 to 13.9 degrees, at a magnification of -0.096 to -0.158. The
table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 32.2 | 4.8 | 22.6 | 304.096 | -0.096 | 43.83 | 38.204097 |
| 2 | 50.2 | 4.5 | 13.9 | 333.282 | -0.158 | 2.5 | 50.347911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.94 | 5.1 | 1.6968 / 55.5 | element 1 |
| 2 | -389.343 | 3.4 | air |  |
| 3 | 420.356 | 2.1 | 1.8061 / 40.9 | element 2 |
| 4 | 65.941 | 5.5 | air |  |
| 5 | 171.109 | 2 | 1.8061 / 40.9 | element 3 |
| 6 | 32.566 | 8.1 | air |  |
| 7 | 38.216 | 4 | 1.80518 / 25.4 | element 4 |
| 8 | 72.563 | d8 | air |  |
| 9 | 22.55 | 2.8 | 1.8061 / 40.9 | element 5 |
| 10 | 103.797 | 0.1 | air |  |
| 11 | 16.987 | 2.7 | 1.72916 / 54.7 | element 6 |
| 12 | 38.277 | 1.97 | air |  |
| 13 | 255.112 | 1.25 | 1.80518 / 25.4 | element 7 |
| 14 | 13.169 | 6.15 | air |  |
| 15 | -100.371 | 2.8 | 1.72916 / 54.7 | element 8 |
| 16 | -41.793 | 0.2 | air |  |
| 17 | 256.437 | 2.5 | 1.734 / 51.5 | element 9 |
| 18 | -81.925 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.2 | mm | 0.129 | printed | lens table of Example 3 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.096 |  | 0.00096 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50.2 | mm | 0.201 | printed | lens table of Example 3 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.158 |  | 0.00158 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- A numerical aperture of 0.1.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent does not print the object distances. They were calculated from the printed distance
  from object to image, L = 436.8. The printed magnifications then follow.
