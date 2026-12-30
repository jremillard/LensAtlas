# Zoom photo system for a microscope, 45 to 900 mm

- lens: US6807014B2/embodiment-7
- source: US6807014B2
- example: Embodiment 7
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
| 1 | 57.949 | 36.675 | 0.492 | 3.795 | 2.88 | 5.08 |
| 2 | 41.577 | 4.993 | 30.88 | 21.462 | 9.72 | 1.75 |
| 3 | 15.054 | 45.96 | 7.667 | 30.231 | 17.1 | 0.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 171 | air |  |
| 2 | 106.0143 | 4.0678 | 1.48749 / 70.23 |  |
| 3 | -105.4374 | 0.11 | air |  |
| 4 | 94.8357 | 5.033 | 1.497 / 81.54 |  |
| 5 | -65.2476 | 2 | 1.834 / 37.16 |  |
| 6 | -1384.1281 | 44.6032 | air |  |
| 7 | 330.8979 | 4.2853 | 1.48749 / 70.23 |  |
| 8 | -85.0918 | d8 | air |  |
| 9 | 35.8219 | 1.4929 | 1.72916 / 54.68 |  |
| 10 | 9.9369 | 1.4888 | 1.76182 / 26.52 |  |
| 11 | 13.4216 | d11 | air |  |
| 12 | 26.1077 | 1.9772 | 1.7495 / 35.28 |  |
| 13 | 13.1333 | 3.0409 | 1.48749 / 70.23 |  |
| 14 | -21.8061 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | -25300 | 3.2588 | 1.6779 / 55.34 |  |
| 17 | -29.7574 | 0.1 | air |  |
| 18 | 16.783 | 2.9961 | 1.76182 / 26.52 |  |
| 19 | 9.934 | 2.998 | 1.497 / 81.54 |  |
| 20 | -336.8033 | d20 | air |  |
| 21 | -22.0556 | 1.1986 | 1.755 / 52.32 |  |
| 22 | 14.4164 | 1.7324 | air |  |
| 23 | -6.6079 | 6.0423 | 1.755 / 52.32 |  |
| 24 | 33.4647 | 4.8811 | 1.48749 / 70.23 |  |
| 25 | -9.0389 | 0.1 | air |  |
| 26 | -8062.4705 | 2.2234 | 1.755 / 52.32 |  |
| 27 | -25.5181 | 40.9587 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -45 | mm | 0.23 | printed | table, printed without the minus sign |
| f_2 | focal length | position 2 | -180 | mm | 0.9 | printed | table, printed without the minus sign |
| f_3 | focal length | position 3 | -900 | mm | 4.5 | printed | table, printed without the minus sign |
| bf_1 | distance of the image from the last surface | position 1, object at infinity | 40.9587 | mm | 0.1 | printed | table |
| bf_2 | distance of the image from the last surface | position 2, object at infinity | 40.9587 | mm | 0.1 | printed | table |
| bf_3 | distance of the image from the last surface | position 3, object at infinity | 40.9587 | mm | 0.1 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: negative, because the lens forms a picture inside and shows it again the other way
  up. The patent prints only the size.
- Entrance pupil diameter: calculated, 2 times the focal length times the printed numerical aperture
  on the side of the image (0.032, 0.027, 0.0095).
- Half field: calculated from the printed image heights of 4, 5.5 and 5.5 mm and the focal length.
- The stop is closed to 1.79 mm in position 1 and 5.03 mm in position 2; in the other positions it
  is open and the microscope objective in front sets the beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
