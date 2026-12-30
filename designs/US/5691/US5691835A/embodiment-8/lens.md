# Four-element f-theta scan lens with toric faces for several laser beams, eighth embodiment

- lens: US5691835A/embodiment-8
- source: US5691835A
- example: Eighth embodiment, Table 8, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 24.9
- wavelength_um: 0.78
- reading: AI

## Description

A scan lens by Asahi for a laser printer, together with the cylinder lens in front of the turning
mirror. Four lenses focus the beam on a straight line. They are bent differently along and across
the line, so that lines written next to each other by several beams stay straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which color the refractive index holds. It is taken as the index for
  the laser light, and 780 nm is a guess.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 24.9 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | cylinder | y: infinity, x: 43.41 | 4 | 1.51072 |  |
| 2 | sphere | infinity | 84.91 | air |  |
| 3 | sphere | infinity | 73.53 | air | stop, turning mirror (polygon) |
| 4 | sphere | -368.531 | 10 | 1.60910 |  |
| 5 | cylinder | y: infinity, x: 69 | 16.966 | air |  |
| 6 | sphere | 1485.554 | 30 | 1.78569 |  |
| 7 | toroid | y: -182.549, x: -50.46 | 10.457 | air |  |
| 8 | sphere | -3109.313 | 25 | 1.71230 |  |
| 9 | sphere | -248.193 | 11.105 | air |  |
| 10 | sphere | -188.935 | 10 | 1.60910 |  |
| 11 | sphere | -2089.608 | 265.863 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line | 299.364 | mm | 0.3 | printed | text above Table 8 |
| bf | image distance from the last surface | along the scan line | 265.863 | mm | 0.1 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The turning mirror is drawn unfolded as a flat stop, surface 3.
- Across the scan line the cylinder lens focuses the beam near the mirror, and the four lenses make
  an image of this line. On the axis the table gives this image behind the printed image place (by
  more than 10 mm). The text does not explain this, so no value is given for that plane.
- Printed F-number: 24.9 along the scan line and 35.2 across it.
- The table was read by an AI from the text of the patent and traced before it was taken.
