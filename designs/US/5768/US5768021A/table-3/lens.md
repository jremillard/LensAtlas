# Lens for reading pictures, 1.84 times larger, 100 mm, f/2.8, embodiment 2

- lens: US5768021A/table-3
- source: US5768021A
- example: Embodiment 2, Table 3 in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 10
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

- Object at a distance of 113.161 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.232 | 10.65 | 1.8042 / 46.5 | element 1 |
| 2 | -671 | 0.71 | air |  |
| 3 | 37.658 | 12.1 | 1.8042 / 46.5 | element 2 |
| 4 | 233.02 | 2.48 | 1.68893 / 31.16 | element 3 |
| 5 | 26.75 | 12.14 | air |  |
| 6 | infinity | 10.72 | air | stop |
| 7 | -29.769 | 2.48 | 1.80518 / 25.46 | element 4 |
| 8 | 177.83 | 18.17 | 1.56908 / 71.3 | element 5 |
| 9 | -41.022 | 0.71 | air |  |
| 10 | 864.69 | 11.36 | 1.80518 / 25.46 | element 6 |
| 11 | -89.95 | 216.0901 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2, Table 3 in text.md |
| magnification | magnification |  | -1.84 |  | 0.008 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed F-number and focal length are for an object at infinity.
- The patent prints the magnification but not the distance of the object, which is calculated from
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.
