# Camera lens looking through a projection lens, 26 elements, 0.3765 mm, f/1.2

- lens: US11067876B2/camera-path
- source: US11067876B2
- example: Camera path, in text.md
- type: projection lens
- elements: 26
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.3765
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens looking through a projection lens by Fujifilm from the patent "Projection display
device". It has 26 elements with spherical surfaces only. The focal length is 0.3765 mm at f/1.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 69.71143 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.52979 | 0.49711 | 1.53158 / 55.08 |  |
| 2 | -9.78258 | 1.12717 | air |  |
| 3 | 7.41222 | 0.2659 | 1.83481 / 42.73 |  |
| 4 | 3.841 | 0.96784 | air |  |
| 5 | 6.79133 | 0.20231 | 1.91082 / 35.25 |  |
| 6 | 2.85544 | 1.6968 | air |  |
| 7 | -10.31944 | 0.15607 | 1.72916 / 54.68 |  |
| 8 | 5.18368 | 3.53413 | air |  |
| 9 | 19.11469 | 0.83469 | 1.8061 / 33.27 |  |
| 10 | -8.8645 | 0.44996 | air |  |
| 11 | 8.55012 | 0.31445 | 1.84666 / 23.78 |  |
| 12 | 13.42367 | 3.08867 | air |  |
| 13 | infinity | 3.12141 | air |  |
| 14 | 8.11512 | 1.16301 | 1.497 / 81.61 |  |
| 15 | -8.11512 | 0.16994 | air |  |
| 16 | 16.79265 | 1.58729 | 1.6779 / 55.34 |  |
| 17 | -3.30395 | 0.00116 | 1.56002 / 37.65 |  |
| 18 | -3.30395 | 0.15607 | 1.80518 / 25.46 |  |
| 19 | 3.30395 | 0.00116 | 1.56002 / 37.65 |  |
| 20 | 3.30395 | 1.67747 | 1.497 / 81.61 |  |
| 21 | -8.14008 | 0.50752 | air |  |
| 22 | -4.83016 | 0.63584 | 1.51007 / 56.24 |  |
| 23 | -3.61335 | 2.97574 | air |  |
| 24 | 15.47172 | 0.89712 | 1.84666 / 23.78 |  |
| 25 | -23.48872 | 12.7365 | air |  |
| 26 | infinity | 7.58964 | air |  |
| 27 | 29.83935 | 0.81041 | 1.497 / 81.61 |  |
| 28 | -13.72357 | 0.03584 | air |  |
| 29 | 8.58415 | 0.80925 | 1.497 / 81.61 |  |
| 30 | -99.09564 | 0.04624 | air |  |
| 31 | 4.23574 | 0.86706 | 1.6779 / 55.34 |  |
| 32 | 12.44224 | 0.04624 | air |  |
| 33 | 2.85565 | 1.05897 | 1.497 / 81.61 |  |
| 34 | -42.48582 | 0.00116 | 1.56002 / 37.65 |  |
| 35 | -42.48582 | 0.50405 | 1.64769 / 33.79 |  |
| 36 | 1.41846 | 0.82551 | air |  |
| 37 | -17.98637 | 0.24509 | 1.72825 / 28.46 |  |
| 38 | 1.37758 | 0.00116 | 1.56002 / 37.65 |  |
| 39 | 1.37758 | 0.82081 | 1.83481 / 42.74 |  |
| 40 | 16.43835 | 0.23122 | air |  |
| 41 | infinity | 1.16764 | air |  |
| 42 | 3.62022 | 0.12139 | 1.804 / 46.53 |  |
| 43 | 1.36556 | 0.00116 | 1.56002 / 37.65 |  |
| 44 | 1.36556 | 0.64856 | 1.80518 / 25.46 |  |
| 45 | -6.93918 | 1.41945 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance behind the last surface |  | 1.42 | mm | 0.01 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The projector and its camera share the first six lenses and a beam splitter ("separation member",
  drawn as a plane face without glass). This is the path of the camera, listed from the screen to
  the image sensor. The patent counts distances and radii with the opposite sign here. The projector
  path is the other lens of this patent.
- The two magnifications, 1/107.8 for the projector and 1/193.2 for the camera, give the printed
  0.56 for the way from the display over the screen to the sensor.
- The patent prints no focal length for one path alone. The value in the head is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
