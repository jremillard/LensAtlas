# Zoom photo system for a microscope, 45 to 360 mm

- lens: US6807014B2/embodiment-6
- source: US6807014B2
- example: Embodiment 6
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
| 1 | 83.259 | 8.032 | 0.782 | 39.831 | 2.88 | 5.08 |
| 2 | 49.445 | 7.404 | 15.407 | 59.65 | 9.22 | 2.19 |
| 3 | 1.996 | 82.045 | 20.761 | 27.103 | 14.4 | 0.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 121 | air |  |
| 2 | 86.4522 | 4.36 | 1.48749 / 70.23 |  |
| 3 | -104.53 | 0.34 | air |  |
| 4 | 152.9995 | 3.9661 | 1.497 / 81.54 |  |
| 5 | -62.2291 | 2.9996 | 1.834 / 37.16 |  |
| 6 | -1231.9922 | 50.1501 | air |  |
| 7 | 78.5162 | 4.1 | 1.48749 / 70.23 |  |
| 8 | -147.3165 | d8 | air |  |
| 9 | 162.9484 | 2 | 1.755 / 52.32 |  |
| 10 | 17.845 | 1.5 | 1.7847 / 26.29 |  |
| 11 | 33.4446 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 16.2349 | 4.5112 | 1.76182 / 26.52 |  |
| 14 | 8.6452 | 2.7573 | 1.497 / 81.54 |  |
| 15 | -70.5196 | 2.6559 | air |  |
| 16 | 29.9158 | 1.9672 | 1.741 / 52.64 |  |
| 17 | -59.0331 | d17 | air |  |
| 18 | infinity | 6 | air | stop |
| 19 | 24.2288 | 1.2 | 1.755 / 52.32 |  |
| 20 | 9.0169 | 5.3871 | air |  |
| 21 | -8.1925 | 1.4989 | 1.8061 / 40.92 |  |
| 22 | 19.6718 | 3.968 | 1.6779 / 55.34 |  |
| 23 | -13.4586 | 0.1 | air |  |
| 24 | 64.0287 | 2.6335 | 1.755 / 52.32 |  |
| 25 | -17.5014 | d25 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -45 | mm | 0.23 | printed | table, printed without the minus sign |
| f_2 | focal length | position 2 | -144 | mm | 0.72 | printed | text, printed without the minus sign |
| f_3 | focal length | position 3 | -360 | mm | 1.8 | printed | text, printed without the minus sign |
| bf_1 | distance of the image from the last surface | position 1, object at infinity | 39.831 | mm | 0.1 | printed | table |
| bf_2 | distance of the image from the last surface | position 2, object at infinity | 59.65 | mm | 0.1 | printed | table |
| bf_3 | distance of the image from the last surface | position 3, object at infinity | 27.103 | mm | 0.1 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: negative, because the lens forms a picture inside and shows it again the other way
  up. The patent prints only the size.
- Entrance pupil diameter: calculated, 2 times the focal length times the printed numerical aperture
  on the side of the image (0.032, 0.032, 0.02).
- Half field: calculated from the printed image heights of 4, 5.5 and 5.5 mm and the focal length.
- The lens has two stops, surfaces 12 and 18. Surface 12 is closed to 2.56 mm in position 1, surface
  18 to 2.86 mm in position 2; in position 3 both are open and the microscope objective sets the
  beam. The System section names the first one.
- The table prints the focal lengths 45, 180 and 900 mm, a copy from the first examples. The text of
  the example says 45, 144 and 360 mm. The surfaces give 45.0, 144.0 and 360.0 mm, and with them the
  printed image distances fit in all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
