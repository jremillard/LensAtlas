# Zoom lens, 17 elements, 14.9 to 109 mm, f/2 to 4.6

- lens: US5978150A/embodiment-8
- source: US5978150A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 14.9 to 109
- f_number: 2 to 4.6
- half_field_deg: 20.26 to 2.9
- magnification: -0.02 to -0.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 14.9 to 109 mm at f/2 to 4.6, with a half field of 20.26 to 2.9
degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 694.036 from surface 1.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | magnification | d7 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.9 | 2 | 20.26 | -0.02 | 0.235 | 42.624 | 1.781 | 14.509 |
| 2 | not given | not given | not given | -0.04 | 7.933 | 27.726 | 12.032 | 11.458 |
| 3 | not given | not given | not given | -0.05 | 10.283 | 22.926 | 15.291 | 10.649 |
| 4 | not given | not given | not given | -0.08 | 14.558 | 12.94 | 22.745 | 8.906 |
| 5 | not given | not given | not given | -0.1 | 16.083 | 8.645 | 26.762 | 7.659 |
| 6 | 109 | 4.6 | 2.9 | -0.14 | 15.969 | 5.358 | 35.491 | 2.331 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 43.517 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 27.8 | 8 | 1.62041 / 60.1 | element 2 |
| 5 | 129.101 | 0.2 | air |  |
| 6 | 37.068 | 4 | 1.6516 / 58.5 | element 3 |
| 7 | 83.553 | d7 | air |  |
| 8 | 48.423 | 1.2 | 1.7481 / 52.3 | element 4 |
| 9 | 17.371 | 4.3 | air |  |
| 10 | 226.333 | 1.2 | 1.77279 / 49.5 | element 5 |
| 11 | 54.698 | 3 | air |  |
| 12 | -47.941 | 3.2 | 1.80518 / 25.3 | element 6 |
| 13 | -20 | 1.1 | 1.6968 / 55.6 | element 7 |
| 14 | -348.221 | d14 | air |  |
| 15 | 81.859 | 2.7 | 1.49782 / 82.5 | element 8 |
| 16 | -23.5 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -32.456 | 0.2 | air |  |
| 18 | 26.736 | 2 | 1.49782 / 82.5 | element 10 |
| 19 | 78.605 | d19 | air |  |
| 20 | -182.084 | 2.5 | 1.80518 / 25.3 | element 11 |
| 21 | -19.2 | 1 | 1.6172 / 54 | element 12 |
| 22 | 37.82 | 3.9 | air |  |
| 23 | -15.77 | 1 | 1.744 / 45 | element 13 |
| 24 | -78.341 | d24 | air |  |
| 25 | -75.571 | 3.5 | 1.79631 / 40.9 | element 14 |
| 26 | -26.078 | 0.2 | air |  |
| 27 | 620.811 | 6 | 1.49782 / 82.5 | element 15 |
| 28 | -17.4 | 1.2 | 1.80518 / 25.3 | element 16 |
| 29 | -41.721 | 0.2 | air |  |
| 30 | 43.004 | 5 | 1.49782 / 82.5 | element 17 |
| 31 | -51.348 | 36.917 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 8 in text.md |
| f_6 | focal length | position 6 | 109 | mm | 0.436 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2 and 3 and 4 and 5.
- Stop: the text allows any place between the second and the fourth lens group.
- The object distance, the magnifications and the image distance fit the table: traced -0.0200,
  -0.0400, -0.0500, -0.0800, -0.1000 and -0.1400. The focal lengths of the middle positions are
  31.09, 39.58, 66.33 and 84.49 mm (calculated).
