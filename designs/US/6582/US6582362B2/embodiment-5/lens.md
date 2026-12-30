# Endoscope objective, 5 elements, 0.88 to 1.04 mm, f/7.83 to 7.53

- lens: US6582362B2/embodiment-5
- source: US6582362B2
- example: Fifth Embodiment in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.88 to 1.04
- f_number: 7.83 to 7.53
- half_field_deg: 43.25 to 44.35
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope that can look at tissue from very near. A lens group moves
to focus on the near object.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 1.04 | 11 | 7.83 | 43.25 | 1.28 | 0.31 | 1.002221 |
| 2 | 0.88 | 1 | 7.53 | 44.35 | 0.47 | 2.11 | 0.0009786351 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5556 | 0.2222 | 1.883 / 40.76 | element 1 |
| 2 | 0.4912 | 0.4202 | air |  |
| 3 | 1.2694 | 0.8628 | 1.84666 / 23.78 | element 2 |
| 4 | 1.1962 | 0.0556 | air |  |
| 5 | 4.4257 | 0.2778 | 1.7725 / 49.6 | element 3 |
| 6 | -0.8038 | d6 | air |  |
| 7 | -7.4387 | 0.1667 | 1.84666 / 23.78 | element 4 |
| 8 | 2.1819 | 0.7778 | 1.72916 / 54.68 | element 5 |
| 9 | -1.5714 | d9 | air |  |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.04 | mm | 0.006 | printed | Fifth Embodiment in text.md |
| f_2 | focal length | position 2 | 0.88 | mm | 0.006 | printed | Fifth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the image height is 1 mm.
- D9 of the normal setting is printed as 0.31. It must be 1.31: the image then lies on the sensor,
  and the sum of the two spaces stays the same (2.59 and 2.58), as it must when only the front
  lenses move.
- The table was read by an AI from the text of the patent and traced before it was taken.
