# Lens for measuring light directions, 4.794 mm, up to 80.5 degrees

- lens: US12298240B2/example-3-angles
- source: US12298240B2
- example: Numerical Value Example 3, first optical system in text.md
- type: conoscope lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.794
- f_number: 2.39
- half_field_deg: 80.5
- wavelength_um: 0.5876
- reading: AI

## Description

Lens for a device that measures how a surface sends out or reflects light. By Konica Minolta, Inc.,
from the patent "Optical system for measuring optical characteristics and device for measuring
optical characteristics". It turns the angle of the light into a place on the sensor: all light that
leaves the spot in one direction meets in one point, up to 80.5 degrees from the axis. The first
lens group also serves the camera of the same device.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.5 degrees.
- Image plane: calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.075 | 5.384 | 1.8467 / 23.78 | element 1 |
| 2 | -7.259 | 0.2 | air |  |
| 3 | -14.509 | 4.535 | 1.7995 / 42.22 | element 2 |
| 4 | -12.05 | 0.2 | air |  |
| 5 | -57.464 | 4.386 | 1.834 / 37.21 | element 3 |
| 6 | -24.879 | 40 | air |  |
| 7 | 72.754 | 10 | 1.7729 / 49.6 | element 4 |
| 8 | -169.608 | 14.427 | air |  |
| 9 | 50.168 | 10 | 1.8216 / 39.07 | element 5 |
| 10 | 24.704 | 18.833 | air |  |
| 11 | 48.264 | 6.568 | 1.8467 / 23.78 | element 6 |
| 12 | -2727.39 | 89.588 | air |  |
| 13 | infinity | 1 | air | aperture stop |
| 14 | -20.861 | 10 | 1.7292 / 54.09 | element 7 |
| 15 | -8.89 | 10 | 1.8467 / 23.78 | element 8 |
| 16 | -23.838 | 0.2 | air |  |
| 17 | 40.85 | 2.32 | 1.755 / 52.32 | element 9 |
| 18 | -116.183 | 25 | air |  |
| 19 | infinity | 15.041 | air | shielding stop, radius 5.8, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed without sign | -4.794 | mm | 0.01 | printed | Numerical Value Example 3, first optical system in text.md |
| f1 | focal length of the first lens group (surfaces 1 to 6) | alone in air | 15.016 | mm | 0.01 | printed | Numerical Value Example 3, first optical system in text.md |
| fB1 | back focus of the first lens group | light from infinity | 24.625 | mm | 0.03 | printed | Numerical Value Example 3, first optical system in text.md |
| fB | distance from the last lens to the image | object at infinity | 40.04 | mm | 0.05 | printed | Numerical Value Example 3, first optical system in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The measured spot lies 2.559 in front of surface 1. Light that leaves it at one angle is parallel,
  so it is written here as light from infinity. It meets at one point of the image: the picture
  shows how much light goes in each direction.
- The last number of the table, 5.8, is the radius of the shielding stop, not a space. The image
  plane is calculated; it agrees with the printed distance fB = 40.04 from the last lens (40.04).
- The largest angle is 80.5 degrees, at the image height Ymax = 6.18. At half of it the image height
  is printed as 3.31.
- The table was read by an AI from the text of the patent and traced before it was taken.
