# Camera lens, 7 elements, 1 mm, f/2

- lens: US4747677A/embodiment-1
- source: US4747677A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity and finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.05 to -0.2

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system having aberrations corrected
at near distance focusing". It has 7 elements with spherical surfaces only. The focal length is 1 mm
at f/2, at a magnification of -0.05 to -0.2. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | not given | infinity | 0 | 0.2243 | 0.0062 | 0.441335 |
| 2 | not given | not given | not given | 20.837492 | -0.05 | 0.2393 | 0.0162 | 0.48422 |
| 3 | not given | not given | not given | 10.752313 | -0.1 | 0.2385 | 0.0324 | 0.530751 |
| 4 | not given | not given | not given | 5.686098 | -0.2 | 0.2243 | 0.0762 | 0.625966 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6477 | 0.078 | 1.617 / 62.8 | element 1 |
| 2 | 3.2938 | 0.004 | air |  |
| 3 | 0.4539 | 0.0562 | 1.497 / 81.6 | element 2 |
| 4 | 0.886 | 0.0064 | air |  |
| 5 | 0.3857 | 0.1116 | 1.6425 / 58.4 | element 3 |
| 6 | 0.4485 | 0.0432 | air |  |
| 7 | 0.7022 | 0.0197 | 1.7552 / 27.5 | element 4 |
| 8 | 0.2314 | d8 | air |  |
| 9 | -0.3745 | 0.0495 | 1.5814 / 40.8 | element 5 |
| 10 | 0.6167 | 0.0777 | 1.744 / 44.7 | element 6 |
| 11 | -0.5743 | d11 | air |  |
| 12 | 1.8142 | 0.0417 | 1.697 / 48.5 | element 7 |
| 13 | -1.1928 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.05 |  | 0.005 | printed | lens table of Embodiment 1 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.1 |  | 0.05 | printed | lens table of Embodiment 1 in text.md |
| m_4 | magnification, absolute value, object at the given distance | position 4 | 0.2 |  | 0.05 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that the variable space behind surface 8 is just behind the stop.
- Positions 2 to 4 are settings for a near object, with the printed changes of the two spaces added.
  The object distances are not printed; they are calculated from the magnifications, 1/20, 1/10 and
  1/5. The text prints the last one without its 5; it is named with the aberration figures.
