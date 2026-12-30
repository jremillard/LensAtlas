# Projection lens sharing its front with a camera, 24 elements, 0.6751 mm

- lens: US11067876B2/projection-path
- source: US11067876B2
- example: Projection path, in text.md
- type: projection lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.6751
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens sharing its front with a camera by Fujifilm from the patent "Projection display
device". It has 24 elements with spherical surfaces only. The focal length is 0.6751 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 69.71143 from surface 1.
- Stop: 0.933 behind surface 34, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.52979 | 0.49711 | 1.53158 / 55.08 |  |
| 2 | -9.78259 | 1.12717 | air |  |
| 3 | 7.41222 | 0.2659 | 1.83481 / 42.73 |  |
| 4 | 3.84099 | 0.96784 | air |  |
| 5 | 6.79132 | 0.20231 | 1.91082 / 35.25 |  |
| 6 | 2.85544 | 1.6968 | air |  |
| 7 | -10.31944 | 0.15607 | 1.72916 / 54.68 |  |
| 8 | 5.18367 | 3.53413 | air |  |
| 9 | 19.11469 | 0.83469 | 1.8061 / 33.27 |  |
| 10 | -8.8645 | 0.44996 | air |  |
| 11 | 8.55013 | 0.31445 | 1.84666 / 23.78 |  |
| 12 | 13.42367 | 3.08867 | air |  |
| 13 | infinity | 3.12141 | air |  |
| 14 | 8.11511 | 1.16301 | 1.497 / 81.61 |  |
| 15 | -8.11511 | 0.16994 | air |  |
| 16 | 16.79265 | 1.58729 | 1.6779 / 55.34 |  |
| 17 | -3.30395 | 0.00116 | 1.56002 / 37.65 |  |
| 18 | -3.30395 | 0.15607 | 1.80518 / 25.46 |  |
| 19 | 3.30395 | 0.00116 | 1.56002 / 37.65 |  |
| 20 | 3.30395 | 1.67747 | 1.497 / 81.61 |  |
| 21 | -8.14007 | 0.50752 | air |  |
| 22 | -4.83016 | 0.63584 | 1.51007 / 56.24 |  |
| 23 | -3.61335 | 2.97574 | air |  |
| 24 | 15.47172 | 0.89712 | 1.84666 / 23.78 |  |
| 25 | -23.48872 | 6.87981 | air |  |
| 26 | infinity | 4.97113 | air |  |
| 27 | -43.70954 | 0.21965 | 1.8061 / 33.27 |  |
| 28 | 6.24224 | 0.00231 | 1.56002 / 37.65 |  |
| 29 | 6.24224 | 2.05204 | 1.63854 / 55.38 |  |
| 30 | -8.51897 | 0.11561 | air |  |
| 31 | 5.92761 | 1.38729 | 1.6968 / 55.53 |  |
| 32 | infinity | 3.23702 | air |  |
| 33 | 3.15643 | 0.11676 | 1.5927 / 35.31 |  |
| 34 | 2.29873 | 1.33989 | air |  |
| 35 | infinity | 1.27746 | air |  |
| 36 | -2.04959 | 0.11561 | 1.80518 / 25.46 |  |
| 37 | 8.51832 | 0.00116 | 1.56002 / 37.65 |  |
| 38 | 8.51832 | 0.74567 | 1.59282 / 68.62 |  |
| 39 | -3.26747 | 0.02312 | air |  |
| 40 | -38.82244 | 1.51446 | 1.497 / 81.61 |  |
| 41 | -3.18634 | 0.77688 | air |  |
| 42 | 9.35012 | 0.64625 | 1.92286 / 20.88 |  |
| 43 | -18.43605 | 1.95319 | air |  |
| 44 | infinity | 4.57864 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.26564 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance behind the last surface |  | 0.26564 | mm | 0.01 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The projector and its camera share the first six lenses and a beam splitter ("separation member",
  drawn as a plane face without glass). This is the path of the projector, listed here from the
  screen to the display. The patent lists it from the display. The camera path is the other lens of
  this patent.
- The two magnifications, 1/107.8 for the projector and 1/193.2 for the camera, give the printed
  0.56 for the way from the display over the screen to the sensor.
- The patent prints no focal length for one path alone. The value in the head is calculated.
- Stop: not given in the text. Taken here: the light leaves the display parallel to the axis, as in
  most projectors of this kind. The stop is put where a ray that is parallel to the axis there
  crosses the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
