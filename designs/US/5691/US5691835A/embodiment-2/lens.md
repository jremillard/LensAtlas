# Four-element f-theta scan lens with toric faces for several laser beams, second embodiment

- lens: US5691835A/embodiment-2
- source: US5691835A
- example: Second embodiment, Table 2, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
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
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | cylinder | y: infinity, x: 43.41 | 4 | 1.51072 |  |
| 2 | sphere | infinity | 84.91 | air |  |
| 3 | sphere | infinity | 95 | air | stop, turning mirror (polygon) |
| 4 | sphere | -321.842 | 10.354 | 1.54024 |  |
| 5 | cylinder | y: infinity, x: 59.465 | 6.215 | air |  |
| 6 | sphere | 2240.506 | 30 | 1.74411 |  |
| 7 | sphere | -192.939 | 3.903 | air |  |
| 8 | sphere | infinity | 20.738 | 1.71230 |  |
| 9 | toroid | y: -266.583, x: -52.26 | 8.9 | air |  |
| 10 | sphere | -210.712 | 10 | 1.51072 |  |
| 11 | sphere | -1686.786 | 279.789 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line | 299.659 | mm | 0.3 | printed | text above Table 2 |
| bf | image distance from the last surface | along the scan line | 279.789 | mm | 0.1 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The turning mirror is drawn unfolded as a flat stop, surface 3.
- Across the scan line the cylinder lens focuses the beam near the mirror, and the four lenses make
  an image of this line. On the axis the table gives this image behind the printed image place (by
  more than 10 mm). The text does not explain this, so no value is given for that plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
