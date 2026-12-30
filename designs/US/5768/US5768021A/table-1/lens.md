# Lens for reading pictures, 1.84 times larger, 100 mm, f/2.8, embodiment 1

- lens: US5768021A/table-1
- source: US5768021A
- example: Embodiment 1, Table 1 in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 10.3
- magnification: -1.84
- wavelength_um: 0.5876
- reading: AI

## Description

A six-element lens by Fuji Photo Optical that enlarges a film or a picture 1.84 times onto a sensor.
Its glasses are chosen so that heat does not move the image away from the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 112.4 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.3 degrees.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.136 | 11.03 | 1.8042 / 46.5 | element 1 |
| 2 | -591.34 | 0.72 | air |  |
| 3 | 40.183 | 12.96 | 1.8042 / 46.5 | element 2 |
| 4 | 417.51 | 2.65 | 1.69895 / 30.05 | element 3 |
| 5 | 27.552 | 10.74 | air |  |
| 6 | infinity | 9.67 | air | stop |
| 7 | -30.363 | 2.54 | 1.80518 / 25.46 | element 4 |
| 8 | 219.56 | 17.97 | 1.58144 / 40.89 | element 5 |
| 9 | -42.707 | 0.72 | air |  |
| 10 | 9336.3 | 12.21 | 1.834 / 37.34 | element 6 |
| 11 | -83.907 | 221.2565 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1, Table 1 in text.md |
| magnification | magnification |  | -1.84 |  | 0.008 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed F-number and focal length are for an object at infinity.
- The text prints the object distance, 112.4 mm, and 218.648 mm for the image. The table gives 221.3
  mm behind the last surface.
- The table prints 1.51680 for the index of the last lens, with the Abbe number 37.34. That Abbe
  number belongs to a glass with 1.83400, and with it the focal length is 99.994 and the
  magnification -1.847. With 1.51680 they are 117 and -11.
- The table was read by an AI from the text of the patent and traced before it was taken.
