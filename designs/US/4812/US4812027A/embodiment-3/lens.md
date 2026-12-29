# Telephoto lens, 6 elements, 135 mm, f/1.8

- lens: US4812027A/embodiment-3
- source: US4812027A
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 135
- f_number: 1.8
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Gauss type near focus lens". It has 6
elements with spherical surfaces only. The focal length is 135 mm at f/1.8, with a half field of 9
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d12 |
|---|---|---|---|---|---|---|
| 1 | 135 | 1.8 | 9 | infinity | 43 | 58.25065 |
| 2 | not given | not given | not given | 1055.2565 | 18.4431 | 82.807599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.175 | 12.5 | 1.72 / 50.28 | element 1 |
| 2 | 672.339 | 0.2 | air |  |
| 3 | 52.487 | 8.5 | 1.6935 / 53.76 | element 2 |
| 4 | 124.028 | 2.6 | air |  |
| 5 | 292.492 | 9.451 | 1.71736 / 29.48 | element 3 |
| 6 | 32.828 | d6 | air |  |
| 7 | -43.586 | 2.5 | 1.61293 / 36.99 | element 4 |
| 8 | 188.553 | 9.791 | air |  |
| 9 | 525.022 | 6.2 | 1.6935 / 53.76 | element 5 |
| 10 | -55.564 | 0.2 | air |  |
| 11 | 112.917 | 5 | 1.6935 / 53.76 | element 6 |
| 12 | -614.486 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 135 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the front and the rear group, which is a variable space.
- Position 2 is the near end of the focusing range. The object distance is not printed there; the
  one given puts the image at the same place as at infinity. The text says that the lens focuses
  down to about 1.2 m.
- The patent prints Bf as 32.5126 to 57.2621. The table gives 58.25 at infinity, with the printed
  focal length. The page was checked: the numbers are printed like this, so one of them is probably
  a misprint.
