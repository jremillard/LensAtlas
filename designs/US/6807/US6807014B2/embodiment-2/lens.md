# Zoom photo system for a microscope, 45 to 900 mm

- lens: US6807014B2/embodiment-2
- source: US6807014B2
- example: Embodiment 2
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
| 1 | 151.643 | 1.5 | 5.057 | 6.544 | 2.88 | 5.08 |
| 2 | 46.2 | 59.788 | 45.224 | 13.532 | 17.1 | 1.75 |
| 3 | 40.821 | 91.28 | 1.008 | 31.636 | 17.1 | 0.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 171 | air |  |
| 2 | 66.6272 | 3 | 1.834 / 37.16 |  |
| 3 | 32.7099 | 4.7856 | 1.48749 / 70.23 |  |
| 4 | 144.8633 | 0.3 | air |  |
| 5 | 43.4766 | 4.9224 | 1.48749 / 70.23 |  |
| 6 | -247.7255 | d6 | air |  |
| 7 | 224.5351 | 2.8629 | 1.6779 / 55.34 |  |
| 8 | 19.6414 | 1.9606 | 1.64769 / 33.79 |  |
| 9 | 41.213 | d9 | air |  |
| 10 | 32.0373 | 2.2168 | 1.68893 / 31.07 |  |
| 11 | 23.0472 | 2.7845 | 1.497 / 81.54 |  |
| 12 | -56.8075 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 58.8783 | 1.937 | 1.48749 / 70.23 |  |
| 15 | -723.778 | 0.1 | air |  |
| 16 | 8.5331 | 1.0819 | 1.834 / 37.16 |  |
| 17 | 5.6682 | 2.5777 | 1.497 / 81.54 |  |
| 18 | -68.5936 | d18 | air |  |
| 19 | -25.0547 | 1.8 | 1.79952 / 42.22 |  |
| 20 | 4.4807 | 2 | 1.755 / 52.32 |  |
| 21 | 7.9235 | 2.4631 | air |  |
| 22 | -11.5664 | 2 | 1.755 / 52.32 |  |
| 23 | 37.7158 | 3.8464 | 1.48749 / 70.23 |  |
| 24 | -7.5353 | 0.4986 | air |  |
| 25 | 14.991 | 2.62 | 1.788 / 47.37 |  |
| 26 | 83.5118 | 24.9988 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -45 | mm | 0.23 | printed | table, printed without the minus sign |
| f_2 | focal length | position 2 | -180 | mm | 0.9 | printed | table, printed without the minus sign |
| f_3 | focal length | position 3 | -900 | mm | 4.5 | printed | table, printed without the minus sign |
| bf_1 | distance of the image from the last surface | position 1, object at infinity | 24.9988 | mm | 0.1 | printed | table |
| bf_2 | distance of the image from the last surface | position 2, object at infinity | 24.9988 | mm | 0.1 | printed | table |
| bf_3 | distance of the image from the last surface | position 3, object at infinity | 24.9988 | mm | 0.1 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: negative, because the lens forms a picture inside and shows it again the other way
  up. The patent prints only the size.
- Entrance pupil diameter: calculated, 2 times the focal length times the printed numerical aperture
  on the side of the image (0.032, 0.0475, 0.0095).
- Half field: calculated from the printed image heights of 4, 5.5 and 5.5 mm and the focal length.
- The stop is closed to 1.7990 mm in position 1; in the other positions it is open and the
  microscope objective in front sets the beam.
- The number d_3 stands twice in the table; the second one, 4.9224, is d_5.
- The table was read by an AI from the text of the patent and traced before it was taken.
