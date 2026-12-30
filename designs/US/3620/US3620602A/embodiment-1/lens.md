# Afocal zoom attachment for a cine camera, 0.65 to 1.94 times, 7 lenses

- lens: US3620602A/embodiment-1
- source: US3620602A
- example: The preferred embodiment, in text.md
- type: afocal telescope
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom system without a focus of its own, by Ricoh. It stands in front of a fixed lens of 15.5 mm in
a small cine camera or projector, and gives it 10 to 30 mm. The middle group moves, and the last
lens moves a little to keep the light parallel. From the patent "VARIABLE-MAGNIFICATION AFOCAL
OPTICAL LENS SYSTEM".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | entrance pupil diameter | half field (deg) | d5 | d10 |
|---|---|---|---|---|
| 1 | 5.556 | 19.29 | 2.3 | 25.462 |
| 2 | 16.667 | 6.65 | 23.7 | 3.667 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.36 | 4.7 | 1.62041 / 60.3 |  |
| 2 | 404.16 | 0.1 | air |  |
| 3 | 41.755 | 4.2 | 1.62041 / 60.3 |  |
| 4 | 293.2 | 0.85 | 1.76182 / 26.5 |  |
| 5 | 57.173 | d5 | air |  |
| 6 | -136.5 | 3 | 1.75520 / 27.5 |  |
| 7 | -29.525 | 0.7 | 1.62041 / 60.3 |  |
| 8 | 18.19 | 3 | air |  |
| 9 | 66.855 | 0.8 | 1.62041 / 60.3 |  |
| 10 | 25.053 | d10 | air |  |
| 11 | 36.93 | 1.4 | 1.63854 / 55.5 |  |
| 12 | infinity |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles | 0.6451612903 |  | 0.0129 | printed | text: 10 to 30 mm with a lens of 15.5 mm |
| gamma_2 | angular magnification, absolute value | position 2, small angles | 1.935483871 |  | 0.0387 | printed | text: 10 to 30 mm with a lens of 15.5 mm |
| f_group2 | focal length of the second group, surfaces 6 to 10 |  | -18.88 | mm | 0.04 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints R11 = 36.03. With 36.93 the light leaves parallel at both ends of the zoom
  range, to six digits, and the magnifications fit. No other change of one digit does that.
- The patent prints d5 = 23 - 23.7. The first number is 2.3: the three changing spaces then have the
  same sum, 34.081, at both ends.
- The indices n6 and n7 stand in the rows of R10 and R12, which are air. They belong to the lenses 6
  (surface 9) and 7 (surface 11).
- The space d12 to the half mirror behind the lens is 6.319 and 6.714. It is not needed here.
- Aperture and field: the text combines the attachment with a lens of 15.5 mm to focal lengths of
  10 to 30 mm at F/1.8 with a largest image height of 3.5 mm. The entrance pupil is the focal
  length divided by 1.8, the half field the angle whose tangent is 3.5 mm divided by the focal
  length.
- The stop of the camera stands behind the half mirror. Its distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
