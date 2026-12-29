# Zoom lens, 12 elements, 301.07 to 224.609 mm, f/16

- lens: US4650295A/example-1
- source: US4650295A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 301.07 to 224.609
- f_number: 16
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program
- magnification: -1 to -0.333

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Wide angle and variable magnification lens
system for finite distance". It has 12 elements with spherical surfaces only. The focal length is
301.07 to 224.609 mm at f/16, with a half field of 25 degrees, at a magnification of -1 to -0.333.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 12.83 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 301.07 | 16 | 25 | 565.788 | -1 | 1.484 | 1.484 | 565.787042 |
| 2 | not given | 16 | not given | 762.962 | -0.5 | 5.184 | 5.184 | 362.064926 |
| 3 | 224.609 | 16 | not given | 856.666 | -0.333 | 11.184 | 11.184 | 256.894307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.375 | 2.5 | 1.49782 / 82.5 | element 1 |
| 2 | 35.95 | 7 | air |  |
| 3 | 565.724 | 3 | 1.6228 / 57 | element 2 |
| 4 | 121.289 | 0.1 | air |  |
| 5 | 48.665 | 3.8 | 1.64831 / 33.8 | element 3 |
| 6 | 72.048 | d6 | air |  |
| 7 | 65.77 | 5 | 1.62041 / 60.3 | element 4 |
| 8 | infinity | 0.1 | air |  |
| 9 | 41.913 | 5 | 1.53996 / 59.7 | element 5 |
| 10 | 2425.39 | 3 | 1.67163 / 38.9 | element 6 |
| 11 | 41.871 | 25.66 | air |  |
| 12 | -41.871 | 3 | 1.67163 / 38.9 | element 7 |
| 13 | -2425.39 | 5 | 1.53996 / 59.7 | element 8 |
| 14 | -41.913 | 0.1 | air |  |
| 15 | infinity | 5 | 1.62041 / 60.3 | element 9 |
| 16 | -65.77 | d16 | air |  |
| 17 | -72.048 | 3.8 | 1.64831 / 33.8 | element 10 |
| 18 | -48.665 | 0.1 | air |  |
| 19 | -121.289 | 3 | 1.6228 / 57 | element 11 |
| 20 | -565.724 | 7 | air |  |
| 21 | -35.95 | 2.5 | 1.49782 / 82.5 | element 12 |
| 22 | -70.375 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 301.07 | mm | 1.2 | printed | lens table of Example 1 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1 |  | 0.5 | printed | lens table of Example 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.5 |  | 0.05 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 224.609 | mm | 0.898 | printed | lens table of Example 1 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.333 |  | 0.00333 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances are not printed. They are calculated from the printed magnifications.
