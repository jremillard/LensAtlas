# Zoom photo system for a microscope, 45 to 360 mm

- lens: US6807014B2/embodiment-5
- source: US6807014B2
- example: Embodiment 5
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
- Stop: surface 12.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d8 | d11 | d17 | d25 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 83.563 | 24.024 | 1.475 | 34.393 | 2.88 | 5.08 |
| 2 | 61.402 | 9.531 | 7.929 | 64.593 | 9.22 | 2.19 |
| 3 | 4.112 | 75.69 | 19.645 | 44.008 | 14.4 | 0.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 121 | air |  |
| 2 | 65.4479 | 4.36 | 1.48749 / 70.23 |  |
| 3 | -107.6643 | 0.34 | air |  |
| 4 | 188.4021 | 3.572 | 1.497 / 81.54 |  |
| 5 | -51.8179 | 2.9997 | 1.834 / 37.16 |  |
| 6 | -1777.6225 | 37.8461 | air |  |
| 7 | 134.0885 | 4.1 | 1.48749 / 70.23 |  |
| 8 | -97.8666 | d8 | air |  |
| 9 | 90.024 | 2 | 1.755 / 52.32 |  |
| 10 | 21.3734 | 1.5 | 1.7847 / 26.29 |  |
| 11 | 37.7178 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 17.1901 | 4.5101 | 1.76182 / 26.52 |  |
| 14 | 8.9873 | 2.856 | 1.497 / 81.54 |  |
| 15 | -81.2442 | 6.7864 | air |  |
| 16 | 23.5931 | 2.1 | 1.741 / 52.64 |  |
| 17 | -71.7369 | d17 | air |  |
| 18 | infinity | 6 | air | stop |
| 19 | 38.6343 | 1.2 | 1.755 / 52.32 |  |
| 20 | 8.5656 | 2.3709 | air |  |
| 21 | -7.1479 | 1.8251 | 1.7859 / 44.2 |  |
| 22 | 47.4848 | 3.8636 | 1.6516 / 58.55 |  |
| 23 | -12.5359 | 0.1 | air |  |
| 24 | 58.1544 | 2.2154 | 1.755 / 52.32 |  |
| 25 | -19.3344 | d25 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -45 | mm | 0.23 | printed | table, printed without the minus sign |
| f_2 | focal length | position 2 | -144 | mm | 0.72 | printed | text, printed without the minus sign |
| f_3 | focal length | position 3 | -360 | mm | 1.8 | printed | text, printed without the minus sign |
| bf_1 | distance of the image from the last surface | position 1, object at infinity | 34.393 | mm | 0.1 | printed | table |
| bf_2 | distance of the image from the last surface | position 2, object at infinity | 64.593 | mm | 0.1 | printed | table |
| bf_3 | distance of the image from the last surface | position 3, object at infinity | 44.008 | mm | 0.1 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: negative, because the lens forms a picture inside and shows it again the other way
  up. The patent prints only the size.
- Entrance pupil diameter: calculated, 2 times the focal length times the printed numerical aperture
  on the side of the image (0.032, 0.032, 0.02).
- Half field: calculated from the printed image heights of 4, 5.5 and 5.5 mm and the focal length.
- The lens has two stops, surfaces 12 and 18. Surface 12 is closed to 3.22 mm in position 1, surface
  18 to 3.72 mm in position 2; in position 3 both are open and the microscope objective sets the
  beam. The System section names the first one.
- The table prints the focal lengths 45, 180 and 900 mm, a copy from the first examples. The text of
  the example says 45, 144 and 360 mm. The surfaces give 45.0, 144.0 and 360.0 mm, and with them the
  printed image distances fit in all three positions.
- Misprint: r_21 is printed as 7.1479. With -7.1479 the focal lengths are 45.00, 144.00 and 359.96
  mm and the image distances fit within 0.02 mm in all three positions. No other single change of a
  digit does this.
- The table was read by an AI from the text of the patent and traced before it was taken.
