# Zoom photo system for a microscope, 45 to 360 mm

- lens: US6807014B2/embodiment-4
- source: US6807014B2
- example: Embodiment 4
- type: microscope zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: -45
- wavelength_um: 0.5876
- reading: AI

## Description

The part of a microscope behind an objective that makes the light parallel: a zoom lens that throws
the picture on a camera sensor. The front group forms a picture inside the lens, the moving groups
change its size, and the last groups form it again on the sensor. By Olympus. Surface 1 is the plane
from which the distance to the objective is counted.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d8 | d12 | d25 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|
| 1 | 96.002 | 3.887 | 33.215 | 2.7 | 5.08 |
| 2 | 53.833 | 5.78 | 73.491 | 8.64 | 2.19 |
| 3 | 9.584 | 64.922 | 58.598 | 14.4 | 0.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 121 | air |  |
| 2 | 79.1185 | 4.36 | 1.48749 / 70.23 |  |
| 3 | -129.1452 | 0.34 | air |  |
| 4 | 134.8925 | 4.2 | 1.497 / 81.54 |  |
| 5 | -64.5941 | 3.2 | 1.834 / 37.16 |  |
| 6 | -1018.704 | 47.545 | air |  |
| 7 | 233.2438 | 4.1 | 1.48749 / 70.23 |  |
| 8 | -73.1117 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 2190.8495 | 2.17 | 1.755 / 52.32 |  |
| 11 | 15.5321 | 1.5 | 1.7847 / 26.29 |  |
| 12 | 30.5669 | d12 | air |  |
| 13 | 23.3958 | 3.1 | 1.76182 / 26.52 |  |
| 14 | 12.1402 | 2.7 | 1.497 / 81.54 |  |
| 15 | -44.9651 | 2.1639 | air |  |
| 16 | 15.6099 | 2.3703 | 1.6779 / 55.34 |  |
| 17 | -90.4022 | 9.4325 | air |  |
| 18 | 202.7558 | 1.2 | 1.755 / 52.32 |  |
| 19 | 18.2864 | 1.3265 | air |  |
| 20 | -6.5567 | 2.2446 | 1.8061 / 40.92 |  |
| 21 | 18.3072 | 4.762 | 1.6516 / 58.55 |  |
| 22 | -10.9 | 0.1 | air |  |
| 23 | -20900 | 2.0811 | 1.755 / 52.32 |  |
| 24 | -20 | 2 | air |  |
| 25 | infinity | d25 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -45 | mm | 0.45 | printed | table, printed without the minus sign |
| f_2 | focal length | position 2 | -144 | mm | 1.44 | printed | text, printed without the minus sign |
| f_3 | focal length | position 3 | -360 | mm | 3.6 | printed | text, printed without the minus sign |
| bf_1 | distance of the image from the last surface | position 1, object at infinity | 33.215 | mm | 0.7 | printed | table |
| bf_2 | distance of the image from the last surface | position 2, object at infinity | 73.491 | mm | 0.7 | printed | table |
| bf_3 | distance of the image from the last surface | position 3, object at infinity | 58.598 | mm | 0.7 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: negative, because the lens forms a picture inside and shows it again the other way
  up. The patent prints only the size.
- Entrance pupil diameter: calculated, 2 times the focal length times the printed numerical aperture
  on the side of the image (0.03, 0.03, 0.02).
- Half field: calculated from the printed image heights of 4, 5.5 and 5.5 mm and the focal length.
- The lens has two stops, surfaces 9 and 25. Surface 9 is closed to 2.24 mm in position 1, surface
  25 to 4.41 mm in position 2; in position 3 both are open and the microscope objective sets the
  beam. The System section names the first one.
- The table prints the focal lengths 45, 180 and 900 mm, a copy from the first examples. The text of
  the example says 45, 144 and 360 mm. The surfaces give 44.8, 142.8 and 357.6 mm, and with them the
  printed image distances fit in all three positions.
- Surfaces 22 to 24 are printed with three digits only (-1.09 x 10^1, -2.09 x 10^4, -2.00 x 10^1).
  That is why the focal length and the image distance are off by up to 0.9 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
