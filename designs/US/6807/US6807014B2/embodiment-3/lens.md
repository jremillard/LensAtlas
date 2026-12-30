# Zoom photo system for a microscope, 45 to 900 mm

- lens: US6807014B2/embodiment-3
- source: US6807014B2
- example: Embodiment 3
- type: microscope zoom lens
- elements: 15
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
- Stop: surface 15.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d8 | d11 | d14 | d20 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 57.957 | 28.819 | 2.419 | 3.797 | 2.88 | 5.08 |
| 2 | 38.572 | 5.002 | 26.379 | 23.04 | 17.1 | 1.75 |
| 3 | 11.012 | 40.222 | 3.678 | 38.079 | 17.1 | 0.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 171 | air |  |
| 2 | 83.7637 | 4.2251 | 1.48749 / 70.23 |  |
| 3 | -122.3144 | 0.11 | air |  |
| 4 | 119.605 | 4.8276 | 1.497 / 81.54 |  |
| 5 | -66.7389 | 2 | 1.834 / 37.16 |  |
| 6 | -872.6535 | 54.2925 | air |  |
| 7 | 290.0087 | 4.5274 | 1.48749 / 70.23 |  |
| 8 | -89.6797 | d8 | air |  |
| 9 | 36.2112 | 0.8953 | 1.72916 / 54.68 |  |
| 10 | 10.115 | 1.4238 | 1.76182 / 26.52 |  |
| 11 | 14.5283 | d11 | air |  |
| 12 | 21.4153 | 2.3322 | 1.7495 / 35.28 |  |
| 13 | 11.7863 | 2.9693 | 1.48749 / 70.23 |  |
| 14 | -23.1627 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | -104.5021 | 1.872 | 1.6779 / 55.34 |  |
| 17 | -27.2425 | 0.1 | air |  |
| 18 | 17.9714 | 2 | 1.76182 / 26.52 |  |
| 19 | 10.8489 | 3 | 1.497 / 81.54 |  |
| 20 | -79.1553 | d20 | air |  |
| 21 | 489.6959 | 1.1989 | 1.755 / 52.32 |  |
| 22 | 11.0202 | 1.8964 | air |  |
| 23 | -5.1555 | 4.359 | 1.755 / 52.32 |  |
| 24 | 28.5111 | 5.1668 | 1.48749 / 70.23 |  |
| 25 | -7.7846 | 0.1 | air |  |
| 26 | -10400 | 2.1066 | 1.755 / 52.32 |  |
| 27 | -22.2202 | 41.1071 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -45 | mm | 0.23 | printed | table, printed without the minus sign |
| f_2 | focal length | position 2 | -180 | mm | 0.9 | printed | table, printed without the minus sign |
| f_3 | focal length | position 3 | -900 | mm | 4.5 | printed | table, printed without the minus sign |
| bf_1 | distance of the image from the last surface | position 1, object at infinity | 41.1071 | mm | 0.1 | printed | table |
| bf_2 | distance of the image from the last surface | position 2, object at infinity | 41.1071 | mm | 0.1 | printed | table |
| bf_3 | distance of the image from the last surface | position 3, object at infinity | 41.1071 | mm | 0.1 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: negative, because the lens forms a picture inside and shows it again the other way
  up. The patent prints only the size.
- Entrance pupil diameter: calculated, 2 times the focal length times the printed numerical aperture
  on the side of the image (0.032, 0.0475, 0.0095).
- Half field: calculated from the printed image heights of 4, 5.5 and 5.5 mm and the focal length.
- The stop is closed to 2.7 mm in position 1; in the other positions it is open and the microscope
  objective in front sets the beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
