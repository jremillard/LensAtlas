# Telephoto lens, 8 elements, 100 mm, f/2.3

- lens: US4726669A/example-1
- source: US4726669A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.3
- half_field_deg: 6.8
- wavelength_um: 0.5876
- reading: program
- magnification: -0.12

## Description

A telephoto lens from the patent "High relative aperture objective lens system with compound
focusing". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.3, with
a half field of 6.8 degrees, at a magnification of -0.12. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 3.055 behind surface 8, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d6 | d11 | d14 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.3 | 6.8 | infinity | 0 | 1.67 | 14.99 | 9.99 | 44.708683 |
| 2 | not given | not given | not given | 890.893682 | -0.12 | 0.24 | 16.41 | 0.32 | 54.420847 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.604 | 6.66 | 1.589 / 6.12 | element 1 |
| 2 | -1112.252 | d2 | air |  |
| 3 | 34.355 | 7.77 | 1.497 / 81.6 | element 2 |
| 4 | 3149.161 | 0.06 | air |  |
| 5 | infinity | 2.22 | 1.785 / 25.9 | element 3 |
| 6 | 72.824 | d6 | air |  |
| 7 | 991.259 | 1.39 | 1.772 / 49.7 | element 4 |
| 8 | 22.317 | 6.11 | air |  |
| 9 | -31.786 | 4.44 | 1.806 / 40.9 | element 5 |
| 10 | -13.67 | 1.39 | 1.772 / 49.7 | element 6 |
| 11 | -36.997 | d11 | air |  |
| 12 | 52.449 | 1.39 | 1.728 / 28.4 | element 7 |
| 13 | 28.378 | 3.33 | 1.772 / 49.7 | element 8 |
| 14 | -376.983 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.12 |  | 0.005 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- The back focus: 44.79.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the Abbe number of surface 1 as 6.12. In Example 2 the same glass has 61.2.
- Field: the table prints +/- 618. The aberration figure shows 6.8°.
- Position 2 is the setting for a near object. Its distance is not printed; it is calculated from
  the magnification, -0.12.
- Stop: the text says that it is inside the third lens component; FIG. 1b shows it in the space
  between surfaces 8 and 9. The middle of the space is taken.
