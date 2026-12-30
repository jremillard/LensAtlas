# Camera lens for looking at the measured surface, F/8

- lens: US12298240B2/example-2-camera
- source: US12298240B2
- example: Numerical Value Example 2, second optical system in text.md
- type: machine vision lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 8.0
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

- Object at a distance of 2.614 from surface 1.
- Stop: surface 9.
- F-number 8 (on the side of the image).
- Field: object heights up to 2.95.
- Image plane at the printed distance, the last thickness.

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
| 8 | -119.381 | 5 | air |  |
| 9 | infinity | 5 | air | aperture stop |
| 10 | infinity | 25 | air | folding mirror, drawn unfolded |
| 11 | 61.579 | 3.342 | 1.5163 / 64.14 | element 5 |
| 12 | -32.022 | 3.293 | air |  |
| 13 | 20.18 | 4.666 | 1.5163 / 64.14 | element 6 |
| 14 | 178.183 | 0.208 | air |  |
| 15 | 9.724 | 3.515 | 1.5163 / 64.14 | element 7 |
| 16 | 13.676 | 10.13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | -23.258 | mm | 0.01 | printed | Numerical Value Example 2, second optical system in text.md |
| fB | distance from the last lens to the image | object 2.614 in front of surface 1 | 10.13 | mm | 0.01 | printed | Numerical Value Example 2, second optical system in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last number of the table, 7.914, is the free radius of the last surface, not a space. The
  image distance is the printed fB = 10.13.
- The calculated magnification is -1.2193. The printed picture diameter 2Y = 7.2 belongs to an
  object of 5.90 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
