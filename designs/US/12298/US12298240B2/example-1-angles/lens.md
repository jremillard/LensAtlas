# Lens for measuring light directions, 4.86 mm, up to 80.9 degrees

- lens: US12298240B2/example-1-angles
- source: US12298240B2
- example: Numerical Value Example 1, first optical system in text.md
- type: conoscope lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 2.41
- half_field_deg: 80.9
- wavelength_um: 0.5876
- reading: AI

## Description

Lens for a device that measures how a surface sends out or reflects light. By Konica Minolta, Inc.,
from the patent "Optical system for measuring optical characteristics and device for measuring
optical characteristics". It turns the angle of the light into a place on the sensor: all light that
leaves the spot in one direction meets in one point, up to 80.9 degrees from the axis. The first
lens group also serves the camera of the same device.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.9 degrees.
- Image plane: calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.517 | 6.814 | 1.8467 / 23.78 | element 1 |
| 2 | -8.251 | 0.2 | air |  |
| 3 | -22.577 | 4.522 | 1.7995 / 42.22 | element 2 |
| 4 | -15.16 | 0.2 | air |  |
| 5 | -334.497 | 4.137 | 1.834 / 37.21 | element 3 |
| 6 | -38.094 | 40 | air |  |
| 7 | 52.724 | 5.68 | 1.834 / 37.21 | element 4 |
| 8 | 348.608 | 8.715 | air |  |
| 9 | 42.136 | 10 | 1.788 / 47.37 | element 5 |
| 10 | 20.459 | 8.237 | air |  |
| 11 | 32.593 | 10 | 1.8467 / 23.78 | element 6 |
| 12 | 98.88 | 102.751 | air |  |
| 13 | infinity | 3.403 | air | aperture stop |
| 14 | 293.946 | 3.203 | 1.7292 / 54.09 | element 7 |
| 15 | -19.202 | 1 | 1.8467 / 23.78 | element 8 |
| 16 | -53.888 | 0.2 | air |  |
| 17 | 29.223 | 1.948 | 1.755 / 52.32 | element 9 |
| 18 | 89.68 | 25 | air |  |
| 19 | infinity | 14.87 | air | shielding stop, radius 5.5, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the first lens group (surfaces 1 to 6) | alone in air | 12.658 | mm | 0.01 | printed | Numerical Value Example 1, first optical system in text.md |
| fB1 | back focus of the first lens group | light from infinity | 18.14 | mm | 0.03 | printed | Numerical Value Example 1, first optical system in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The measured spot lies 2.194 in front of surface 1. Light that leaves it at one angle is parallel,
  so it is written here as light from infinity. It meets at one point of the image: the picture
  shows how much light goes in each direction.
- The last number of the table, 5.5, is the radius of the shielding stop, not a space. The image
  plane is calculated; it agrees with the printed distance fB = 40.05 from the last lens (39.87).
- The largest angle is 80.9 degrees, at the image height Ymax = 6.18. At half of it the image height
  is printed as 3.375.
- The printed focal length of the whole system, 4.860, does not follow; the calculated one is 4.748
  and fB 39.87. The first lens group follows exactly, so the fault is behind it. Both printed values
  would follow with a space of 99.42 instead of 102.751 in front of the aperture stop, but nothing
  else proves this. The table keeps the printed number.
- The table was read by an AI from the text of the patent and traced before it was taken.
