# Endoscope objective with two field angles, switched by a relay lens

- lens: US5748385A/table-1
- source: US5748385A
- example: Tables 1 and 2, in text.md
- type: endoscope
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Fuji Photo Optical for the tip of an endoscope. The front lenses make a first picture, and
a small relay lens hands it on to the sensor or the fiber bundle. The relay lens can jump between
two places. In both the picture is sharp, but its size and with it the field of view change.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Numerical aperture at the object 0.008.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | half field (deg) | d12 | d18 |
|---|---|---|---|---|
| 1 | 10 | 52.36 | 4 | 3.4 |
| 2 | 10 | 38.23 | 3.4 | 4 |
| 3 | 20.11 | 64.63 | 4.4 | 3.1 |
| 4 | 5.37 | 37.14 | 3.4 | 4.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.81550 / 44.4 |  |
| 2 | 0.7018 | 0.25 | air |  |
| 3 | 11.5555 | 0.95 | 1.72342 / 38.0 |  |
| 4 | infinity | 0.05 | air |  |
| 5 | infinity | 0.05 | air | stop |
| 6 | -6.1735 | 1 | 1.72000 / 50.3 |  |
| 7 | -1.1219 | 0.1 | air |  |
| 8 | 4.1339 | 1.3 | 1.72000 / 50.3 |  |
| 9 | -0.953 | 0.4 | 1.78472 / 25.7 |  |
| 10 | -5.7925 | 1.8 | air |  |
| 11 | 4.4328 | 0.5 | 1.62041 / 60.3 |  |
| 12 | -3.1553 | d12 | air |  |
| 13 | 1.8283 | 0.5 | 1.62041 / 60.3 |  |
| 14 | -0.9837 | 0.2 | 1.79950 / 42.3 |  |
| 15 | -8.6943 | 0.4 | air |  |
| 16 | 8.6943 | 0.2 | 1.79950 / 42.3 |  |
| 17 | 0.9837 | 0.5 | 1.62041 / 60.3 |  |
| 18 | -1.8283 | d18 | air |  |
| 19 | -2.2654 | 0.5 | 1.62004 / 36.3 |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface | position 1 | 0 | mm | 0.004 | printed | the picture lies on the last face |
| image_2 | image distance from the last surface | position 2 | 0 | mm | 0.004 | printed | the picture lies on the last face |
| image_3 | image distance from the last surface | position 3 | 0 | mm | 0.004 | printed | the picture lies on the last face |
| image_4 | image distance from the last surface | position 4 | 0 | mm | 0.004 | printed | the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions: 1 and 2 are the wide and the narrow state of table 1, both with the object at 10 mm. 3
  and 4 are the states of table 2, at 20.11 and 5.37 mm.
- Magnification of the relay lens (surfaces 13 to 20): printed -0.957, -1.233, -0.820 and -1.279.
  The table gives -0.957, -1.234, -0.819 and -1.280.
- Field: printed full angles 104 degrees 43 minutes, 76 degrees 27 minutes, 129 degrees 15 minutes
  and 74 degrees 17 minutes. The image has a diameter of 1.60 mm.
- Aperture: not printed. The value is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
