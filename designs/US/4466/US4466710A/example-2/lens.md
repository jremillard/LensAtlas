# Camera lens, 7 elements, 1 mm, f/2.8

- lens: US4466710A/example-2
- source: US4466710A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program
- magnification: -0.5

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture objective lens". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of
23 degrees, at a magnification of -0.5. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 23 | infinity | 0 | 0.1505 | 0.1215 | 0.711479 |
| 2 | not given | not given | not given | 2.6359 | -0.5 | 0.2655 | 0.0064 | 1.289311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8929 | 0.0349 | 1.7859 / 44.2 | element 1 |
| 2 | 14.6518 | 0.0029 | air |  |
| 3 | 0.4345 | 0.0484 | 1.7725 / 49.6 | element 2 |
| 4 | 0.7943 | 0.0332 | air |  |
| 5 | 1.6085 | 0.04 | 1.6727 / 32.1 | element 3 |
| 6 | 0.3315 | d6 | air |  |
| 7 | -0.2544 | 0.029 | 1.74077 / 27.8 | element 4 |
| 8 | -0.635 | 0.0509 | 1.7725 / 49.6 | element 5 |
| 9 | -0.3326 | 0.0029 | air |  |
| 10 | -0.9603 | 0.0387 | 1.8061 / 40.9 | element 6 |
| 11 | -0.4698 | d11 | air |  |
| 12 | 2.1233 | 0.031 | 1.60738 / 56.8 | element 7 |
| 13 | 5.9731 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.5 |  | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is in the variable space between the first and the second lens
  component.
- Position 2 is the setting for a magnification of 1/2. Its object distance is not printed; 2.6359
  was calculated from the magnification.
