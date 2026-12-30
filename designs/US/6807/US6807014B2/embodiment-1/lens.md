# Zoom photo system for a microscope, 45 to 900 mm

- lens: US6807014B2/embodiment-1
- source: US6807014B2
- example: Embodiment 1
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
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d6 | d9 | d12 | d18 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 155.234 | 0.737 | 3.741 | 5.455 | 2.88 | 5.08 |
| 2 | 35.584 | 76.891 | 41.95 | 10.746 | 17.1 | 1.75 |
| 3 | 25.868 | 113.022 | 0.978 | 25.311 | 17.1 | 0.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 169 | air |  |
| 2 | 67.1869 | 7.547 | 1.48749 / 70.23 |  |
| 3 | -45.9402 | 2.72 | 1.834 / 37.16 |  |
| 4 | -141.2135 | 0.3 | air |  |
| 5 | 387.4084 | 4.51 | 1.48749 / 70.23 |  |
| 6 | -97.1714 | d6 | air |  |
| 7 | 208.2334 | 3.52 | 1.6779 / 55.34 |  |
| 8 | 26.2944 | 2.52 | 1.62004 / 36.26 |  |
| 9 | 57.7801 | d9 | air |  |
| 10 | 584.6562 | 1.4571 | 1.7495 / 35.28 |  |
| 11 | 92.5746 | 1.8738 | 1.741 / 52.64 |  |
| 12 | -38.032 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 8.2077 | 0.826 | 1.834 / 37.16 |  |
| 15 | 5.3328 | 2.2337 | 1.497 / 81.54 |  |
| 16 | 95.6866 | 0.1 | air |  |
| 17 | 26.168 | 1.67 | 1.497 / 81.54 |  |
| 18 | -35.0969 | d18 | air |  |
| 19 | -22.1168 | 1.3365 | 1.72916 / 54.68 |  |
| 20 | 5.2959 | 1.7985 | 1.7552 / 27.51 |  |
| 21 | 5.2442 | 1.6793 | air |  |
| 22 | -14.0659 | 1.663 | 1.834 / 37.16 |  |
| 23 | 9.1381 | 3.0653 | 1.51633 / 64.14 |  |
| 24 | -19.9171 | 0.3573 | air |  |
| 25 | 64.6264 | 4.1578 | 1.755 / 52.32 |  |
| 26 | -9.2262 | 24.9897 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -45 | mm | 0.23 | printed | table, printed without the minus sign |
| f_2 | focal length | position 2 | -180 | mm | 0.9 | printed | table, printed without the minus sign |
| f_3 | focal length | position 3 | -900 | mm | 4.5 | printed | table, printed without the minus sign |
| bf_1 | distance of the image from the last surface | position 1, object at infinity | 24.9897 | mm | 0.1 | printed | table |
| bf_2 | distance of the image from the last surface | position 2, object at infinity | 24.9897 | mm | 0.1 | printed | table |
| bf_3 | distance of the image from the last surface | position 3, object at infinity | 24.9897 | mm | 0.1 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: negative, because the lens forms a picture inside and shows it again the other way
  up. The patent prints only the size.
- Entrance pupil diameter: calculated, 2 times the focal length times the printed numerical aperture
  on the side of the image (0.032, 0.0475, 0.0095).
- Half field: calculated from the printed image heights of 4, 5.5 and 5.5 mm and the focal length.
- The stop is closed to 2.74 mm in position 1; in the other positions it is open and the microscope
  objective in front sets the beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
