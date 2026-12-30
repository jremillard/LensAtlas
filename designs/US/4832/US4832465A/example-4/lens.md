# Zoom copying lens, 188 mm F/6.7, magnification 0.64 to 1.42

- lens: US4832465A/example-4
- source: US4832465A
- example: Example 4, in text.md
- type: copying lens
- elements: 4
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

| position | magnification | object distance | d6 | d8 |
|---|---|---|---|---|
| 1 | -1.42 | 312.023 | 7 | 401.626 |
| 2 | -1 | 375.074 | 3 | 342.588 |
| 3 | -0.64 | 461.132 | 9.51 | 250.184 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.101 | 7.3 | 1.67790 / 55.3 |  |
| 2 | 147.119 | 5.86 | air |  |
| 3 | -204.554 | 4.65 | 1.62004 / 36.3 |  |
| 4 | 38.425 | 11.79 | air |  |
| 5 | 83.017 | 4.43 | 1.69680 / 55.5 |  |
| 6 | -101.649 | d6 | air |  |
| 7 | 288.723 | 4.22 | 1.48749 / 70.1 |  |
| 8 | 75.292 | d8 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 188.314 | mm | 0.56 | printed | head of the table |
| f_first | focal length of the first group, surfaces 1 to 6 |  | 108.85 | mm | 0.65 | printed | condition value f_I/f_M |
| f_second | focal length of the second group, surfaces 7 to 8 |  | -209.59 | mm | 1.68 | printed | condition value -f_II/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the two ends of d6 beside the whole range of magnification. With d6 = 3 at a
  magnification of -1 and d6 = 9.51 at -0.64 the distance from original to copy is the same (758.9
  and 759.1 mm), as it must be. So the smaller value belongs to -1.00X, where the focal length f_M
  is printed.
- d6 at -1.42X is not printed. It is calculated here from the same distance of original to copy. All
  object and image distances are calculated from the table and the magnification.
- Field: the patent prints a full angle of 42 to 36 degrees for the zoom range.
- The patent calculated its values for the e line, so the focal lengths of this table, at the d
  line, are up to 0.1 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
