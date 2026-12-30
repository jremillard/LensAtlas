# Macro lens 180 mm, f/3.6, 14 elements, to life size, example 3

- lens: US6825994B2/example-3
- source: US6825994B2
- example: Numerical Example 3 in text.md
- type: macro lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 160 to 180
- f_number: 3.6
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Photographic optical system". It has 14
elements with spherical surfaces only. The focal length is 160 to 180 mm at f/3.6, with a half field
of 6.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d12 | d17 | d18 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 180 | infinity | 3.6 | 6.85 | 2.71 | 18.99 | 17.49 | 33.11 | 67.70535 |
| 2 | 164.45 | 244.381 | not given | not given | 20.06 | 1.64 | 1.5 | 49.11 | 67.71224 |
| 3 | 160 | 242.896 | not given | not given | 20.06 | 1.64 | 1.5 | 46.83 | 69.94119 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.806 | 4.75 | 1.48749 / 70.2 | element 1 |
| 2 | -167.403 | 0.2 | air |  |
| 3 | 96.493 | 7.61 | 1.497 / 81.5 | element 2 |
| 4 | -115.166 | 2.15 | air |  |
| 5 | -97.473 | 2.7 | 1.801 / 35 | element 3 |
| 6 | -2344.029 | 0.2 | air |  |
| 7 | 77.432 | 3.43 | 1.497 / 81.5 | element 4 |
| 8 | 188.682 | 4.6 | air |  |
| 9 | 51.519 | 2.9 | 1.80518 / 25.4 | element 5 |
| 10 | 39.733 | 1.17 | air |  |
| 11 | 50.039 | 6.08 | 1.48749 / 70.2 | element 6 |
| 12 | -190.512 | d12 | air |  |
| 13 | -230.154 | 1.8 | 1.883 / 40.8 | element 7 |
| 14 | 36.736 | 5.18 | air |  |
| 15 | -80.91 | 1.6 | 1.48749 / 70.2 | element 8 |
| 16 | 38.024 | 4.96 | 1.84666 / 23.9 | element 9 |
| 17 | 460.489 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 34.71 | 6.5 | 1.762 / 40.1 | element 10 |
| 20 | infinity | 0.15 | air |  |
| 21 | 98.551 | 6.5 | 1.497 / 81.5 | element 11 |
| 22 | -46.38 | 2 | 1.5927 / 35.3 | element 12 |
| 23 | 23.152 | d23 | air |  |
| 24 | infinity | 11.36 | air |  |
| 25 | -29.447 | 3 | 1.834 / 37.2 | element 13 |
| 26 | -39.203 | 0.15 | air |  |
| 27 | 120.767 | 6.5 | 1.48749 / 70.2 | element 14 |
| 28 | -58.015 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | Numerical Example 3 in text.md |
| m_2 | magnification | position 2 | -1 |  | 0.005 | printed | Numerical Example 3 in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.005 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is a distant object. Positions 2 and 3 are life size (-1.0): in position 2 the second
  and third lens unit have moved to focus, in position 3 the fourth unit has corrected the focus
  once more.
- The patent prints neither the object distance nor the image distance (d28). The object distances
  of positions 2 and 3 were calculated from the magnification. Then the image lies 225.50, 225.51
  and 225.46 mm behind surface 1, so the film stays in place, which confirms the table.
- Surface 24 is a second stop against stray light.
- The table was read by an AI from the text of the patent and traced before it was taken.
