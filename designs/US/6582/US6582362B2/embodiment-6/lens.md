# Endoscope objective, 5 elements, 1.07 to 1.16 mm, f/8.14 to 8.23

- lens: US6582362B2/embodiment-6
- source: US6582362B2
- example: Sixth Embodiment in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.07 to 1.16
- f_number: 8.14 to 8.23
- half_field_deg: 65.35 to 74.1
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d7 | d10 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 1.16 | 25 | 8.14 | 65.35 | 0.6 | 0.96 | -0.0943989 |
| 2 | 1.07 | 2 | 8.23 | 74.1 | 0.1 | 1.46 | 0.1235382 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.51633 / 64.14 | element 1 |
| 2 | 0.5 | 0.45 | air |  |
| 3 | infinity | 0.03 | air | stop |
| 4 | infinity | 0.6 | 1.883 / 40.76 | element 2 |
| 5 | -1.5 | 0.4 | air |  |
| 6 | 2.5 | 0.6 | 1.6968 / 55.53 | element 3 |
| 7 | -8 | d7 | air |  |
| 8 | 7.8431 | 0.7 | 1.6968 / 55.53 | element 4 |
| 9 | -3.346 | 0.4 | 1.78472 / 25.68 | element 5 |
| 10 | -5.7819 | d10 | air |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.16 | mm | 0.006 | printed | Sixth Embodiment in text.md |
| f_2 | focal length | position 2 | 1.07 | mm | 0.006 | printed | Sixth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the image height is 1 mm.
- The patent prints 0.96 and 1.46 for the space to the image. The traced image lies 0.09 mm in front
  of it and 0.12 mm behind it, which is inside the depth of field that the patent gives.
- The table was read by an AI from the text of the patent and traced before it was taken.
