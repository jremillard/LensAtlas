# Wide-angle camera lens without ghost images, f/2.4, example 1

- lens: US8873167B2/example-1
- source: US8873167B2
- example: Example 1, Table 1, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.4
- half_field_deg: 90.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with a very wide view of 180 degrees for small cameras, from the patent "Wide-angle lenses
with reduced ghost reflections". Its curves are chosen so that light thrown back between the lenses
and the sensor is not brought to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.066 | 1 | 1.773 / 49.61 |  |
| 2 | 5.203 | 3.4 | air |  |
| 3 | infinity | 0.8 | 1.618 / 63.42 |  |
| 4 | 3.711 | 7.9 | air |  |
| 5 | 6.193 | 1.25 | 1.847 / 23.79 |  |
| 6 | 16.321 | 0.16 | air |  |
| 7 | infinity | 2.31 | air | aperture stop |
| 8 | 13.748 | 2.3 | 1.618 / 63.42 |  |
| 9 | -2.898 | 0.5 | 1.923 / 20.88 |  |
| 10 | -7.347 | 0.1 | air |  |
| 11 | 8.783 | 1.75 | 1.623 / 56.95 |  |
| 12 | -34.902 | 2 | air |  |
| 13 | infinity | 0.5 | 1.517 / 64.21 | filter or cover glass |
| 14 | infinity | 2.51 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.17 | filter or cover glass |
| 16 | infinity | 0.13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.007 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.13 | mm | 0.007 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives 32.17 mm for the sum of the distances; those of the table add up to 27.01. Focal
  length and focus follow from the table.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 1.3,
  1.4, 1.0 thousandths of a unit rms, so the table is right. The height of the picture grows evenly
  with the angle: 1.249 at 40 degrees, 0.98 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
