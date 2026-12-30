# Camera lens for looking at the measured surface, F/4

- lens: US12298240B2/example-1-camera
- source: US12298240B2
- example: Numerical Value Example 1, second optical system in text.md
- type: machine vision lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4.0
- wavelength_um: 0.5876
- reading: AI

## Description

Lens that makes a picture of the surface in a device for measuring light directions. By Konica
Minolta, Inc., from the patent "Optical system for measuring optical characteristics and device for
measuring optical characteristics". It looks through the first lens group of the measuring lens; a
mirror sends the light to a second group with its own stop. The chief rays leave the surface nearly
parallel to the axis, as when a person looks at it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2.194 from surface 1.
- Stop: surface 7.
- F-number 4 (on the side of the image).
- Field: object heights up to 3.41.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.517 | 6.814 | 1.8467 / 23.78 | element 1 |
| 2 | -8.251 | 0.2 | air |  |
| 3 | -22.577 | 4.522 | 1.7995 / 42.22 | element 2 |
| 4 | -15.16 | 0.2 | air |  |
| 5 | -334.497 | 4.137 | 1.834 / 37.21 | element 3 |
| 6 | -38.094 | 11 | air |  |
| 7 | infinity | 20 | air | aperture stop |
| 8 | -331.277 | 3.704 | 1.5163 / 64.14 | element 4 |
| 9 | -14.244 | 0.2 | air |  |
| 10 | 14.978 | 3.948 | 1.5163 / 64.14 | element 5 |
| 11 | -134.19 | 0.2 | air |  |
| 12 | 6.779 | 8.1067 | 1.5163 / 64.14 | element 6 |
| 13 | 3.394 | 1.54 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | -729.3 | mm | 10 | printed | Numerical Value Example 1, second optical system in text.md |
| fB | distance from the last lens to the image | object 2.194 in front of surface 1 | 1.54 | mm | 0.01 | printed | Numerical Value Example 1, second optical system in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last number of the table, 2.484, is the free radius of the last surface, not a space. The
  image distance is the printed fB = 1.54.
- The calculated magnification is -0.6578. The printed picture diameter 2Y = 4.48 belongs to an
  object of 6.81 mm.
- The system is nearly afocal, so its focal length of -729.3 reacts strongly to rounding (calculated
  -739.0).
- The table was read by an AI from the text of the patent and traced before it was taken.
