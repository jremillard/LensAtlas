# Zoom copying lens, 188 mm F/6.7, magnification 0.64 to 1.42

- lens: US4832465A/example-6
- source: US4832465A
- example: Example 6, in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 6.7
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine that makes copies between 0.64 and 1.42 times the size of the original,
by Asahi Kogaku (Pentax). The paper and the drum stay where they are; the lens moves, and the space
between its strong positive front group and its weak negative rear group changes a little. From the
patent "Zoom lens for use in copying".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 6.7 (focal length divided by entrance pupil diameter).
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | object distance | d6 | d10 |
|---|---|---|---|---|
| 1 | -1.42 | 310.913 | 8.74 | 397.76 |
| 2 | -1 | 373.678 | 3 | 340.716 |
| 3 | -0.64 | 459.856 | 12.34 | 245.478 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.881 | 7.48 | 1.65844 / 50.9 |  |
| 2 | 128.819 | 4.13 | air |  |
| 3 | -206.66 | 2.01 | 1.62004 / 36.3 |  |
| 4 | 37.833 | 14.7 | air |  |
| 5 | 108.414 | 5.15 | 1.65160 / 58.5 |  |
| 6 | -88.437 | d6 | air |  |
| 7 | 232.395 | 5.06 | 1.64769 / 33.8 |  |
| 8 | -133.867 | 1.9 | air |  |
| 9 | -111.991 | 2.2 | 1.59551 / 39.2 |  |
| 10 | 94.121 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 188.059 | mm | 0.56 | printed | head of the table |
| f_first | focal length of the first group, surfaces 1 to 6 |  | 121.3 | mm | 0.73 | printed | condition value f_I/f_M |
| f_second | focal length of the second group, surfaces 7 to 10 |  | -264.22 | mm | 2.11 | printed | condition value -f_II/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the two ends of d6 beside the whole range of magnification. With d6 = 3 at a
  magnification of -1 and d6 = 12.34 at -0.64 the distance from original to copy is the same (760.0
  and 760.3 mm), as it must be. So the smaller value belongs to -1.00X, where the focal length f_M
  is printed.
- d6 at -1.42X is not printed. It is calculated here from the same distance of original to copy. All
  object and image distances are calculated from the table and the magnification.
- Field: the patent prints a full angle of 42 to 36 degrees for the zoom range.
- The patent calculated its values for the e line, so the focal lengths of this table, at the d
  line, are up to 0.1 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
