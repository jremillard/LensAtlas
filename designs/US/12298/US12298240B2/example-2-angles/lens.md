# Lens for measuring light directions, 4.816 mm, up to 80.2 degrees

- lens: US12298240B2/example-2-angles
- source: US12298240B2
- example: Numerical Value Example 2, first optical system in text.md
- type: conoscope lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.816
- f_number: 2.41
- half_field_deg: 80.2
- wavelength_um: 0.5876
- reading: AI

## Description

Lens for a device that measures how a surface sends out or reflects light. By Konica Minolta, Inc.,
from the patent "Optical system for measuring optical characteristics and device for measuring
optical characteristics". It turns the angle of the light into a place on the sensor: all light that
leaves the spot in one direction meets in one point, up to 80.2 degrees from the axis. The first
lens group also serves the camera of the same device.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.2 degrees.
- Image plane: calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.282 | 5.655 | 1.8467 / 23.78 | element 1 |
| 2 | -8.416 | 0.2 | air |  |
| 3 | -16.951 | 4.653 | 1.7995 / 42.22 | element 2 |
| 4 | -13.783 | 0.2 | air |  |
| 5 | -61.743 | 4.252 | 1.834 / 37.21 | element 3 |
| 6 | -28.714 | 0.2 | air |  |
| 7 | 104.609 | 4.19 | 1.834 / 37.21 | element 4 |
| 8 | -119.381 | 19.86 | air |  |
| 9 | 28.318 | 10 | 1.7815 / 47.25 | element 5 |
| 10 | 20.188 | 21.649 | air |  |
| 11 | 130.935 | 5.577 | 1.8467 / 23.78 | element 6 |
| 12 | -70.705 | 112.231 | air |  |
| 13 | infinity | 10.68 | air | aperture stop |
| 14 | 317.745 | 4.152 | 1.7292 / 54.09 | element 7 |
| 15 | -21.008 | 1 | 1.8467 / 23.78 | element 8 |
| 16 | -62.094 | 0.2 | air |  |
| 17 | 31.571 | 2.687 | 1.755 / 52.32 | element 9 |
| 18 | 133.574 | 25 | air |  |
| 19 | infinity | 15.029 | air | shielding stop, radius 6.2, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed without sign | -4.816 | mm | 0.01 | printed | Numerical Value Example 2, first optical system in text.md |
| f1 | focal length of the first lens group (surfaces 1 to 8) | alone in air | 12.166 | mm | 0.01 | printed | Numerical Value Example 2, first optical system in text.md |
| fB1 | back focus of the first lens group | light from infinity | 14.91 | mm | 0.03 | printed | Numerical Value Example 2, first optical system in text.md |
| fB | distance from the last lens to the image | object at infinity | 40.05 | mm | 0.05 | printed | Numerical Value Example 2, first optical system in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The measured spot lies 2.614 in front of surface 1. Light that leaves it at one angle is parallel,
  so it is written here as light from infinity. It meets at one point of the image: the picture
  shows how much light goes in each direction.
- The last number of the table, 6.2, is the radius of the shielding stop, not a space. The image
  plane is calculated; it agrees with the printed distance fB = 40.05 from the last lens (40.03).
- The largest angle is 80.2 degrees, at the image height Ymax = 6.18. At half of it the image height
  is printed as 3.332.
- The table was read by an AI from the text of the patent and traced before it was taken.
