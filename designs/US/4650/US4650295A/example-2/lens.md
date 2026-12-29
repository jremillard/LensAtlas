# Zoom lens, 12 elements, 299.02 to 223.51 mm, f/16

- lens: US4650295A/example-2
- source: US4650295A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 299.02 to 223.51
- f_number: 16
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program
- magnification: -1 to -0.333

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Wide angle and variable magnification lens
system for finite distance". It has 12 elements with spherical surfaces only. The focal length is
299.02 to 223.51 mm at f/16, with a half field of 25 degrees, at a magnification of -1 to -0.333.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 12.6615 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 299.02 | 16 | 25 | 560.505 | -1 | 5.378 | 5.378 | 560.504269 |
| 2 | not given | 16 | not given | 756.001 | -0.5 | 9.078 | 9.078 | 357.807527 |
| 3 | 223.51 | 16 | not given | 850.864 | -0.333 | 14.978 | 14.978 | 253.852292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.57 | 1.8 | 1.49782 / 82.5 | element 1 |
| 2 | 28.77 | 6.5 | air |  |
| 3 | 242.776 | 3 | 1.62041 / 60.3 | element 2 |
| 4 | 73.363 | 0.21 | air |  |
| 5 | 36.698 | 3.844 | 1.64831 / 33.8 | element 3 |
| 6 | 48.271 | d6 | air |  |
| 7 | 45.776 | 5.283 | 1.58913 / 61.2 | element 4 |
| 8 | 2351.44 | 1.917 | 1.66755 / 42 | element 5 |
| 9 | 32.188 | 1.598 | air |  |
| 10 | 36.4 | 4.218 | 1.6935 / 53.8 | element 6 |
| 11 | 167.732 | 25.323 | air |  |
| 12 | -167.732 | 4.218 | 1.6935 / 53.8 | element 7 |
| 13 | -36.4 | 1.598 | air |  |
| 14 | -32.188 | 1.917 | 1.66755 / 42 | element 8 |
| 15 | -2351.44 | 5.283 | 1.58913 / 61.2 | element 9 |
| 16 | -45.776 | d16 | air |  |
| 17 | -48.271 | 3.844 | 1.64831 / 33.8 | element 10 |
| 18 | -36.698 | 0.21 | air |  |
| 19 | -73.363 | 3 | 1.62041 / 60.3 | element 11 |
| 20 | -242.776 | 6.5 | air |  |
| 21 | -28.77 | 1.8 | 1.49782 / 82.5 | element 12 |
| 22 | -40.57 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 299.02 | mm | 1.2 | printed | lens table of Example 2 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1 |  | 0.5 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.5 |  | 0.05 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 223.51 | mm | 0.894 | printed | lens table of Example 2 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.333 |  | 0.00333 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances are not printed. They are calculated from the printed magnifications.
