# Wide-angle camera lens without ghost images, f/2, example 2

- lens: US8873167B2/example-2
- source: US8873167B2
- example: Example 2, Table 2, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: 2.0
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
| 1 | 13.545 | 1 | 1.804 / 46.57 |  |
| 2 | 4.939 | 3.38 | air |  |
| 3 | infinity | 0.8 | 1.773 / 49.61 |  |
| 4 | 3.839 | 7.74 | air |  |
| 5 | 8.621 | 1.36 | 1.847 / 23.79 |  |
| 6 | infinity | 1.6 | air |  |
| 7 | infinity | 1.51 | air | aperture stop |
| 8 | 21.189 | 2.55 | 1.618 / 63.42 |  |
| 9 | -3.006 | 0.5 | 1.923 / 20.88 |  |
| 10 | -8.007 | 0.1 | air |  |
| 11 | 10.76 | 1.5 | 1.618 / 63.42 |  |
| 12 | -11.633 | 2.32 | air |  |
| 13 | infinity | 0.7 | 1.517 / 64.21 | filter or cover glass |
| 14 | infinity | 2.3 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.17 | filter or cover glass |
| 16 | infinity | 0.13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.006 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.13 | mm | 0.021 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 0.7,
  1.2, 1.2 thousandths of a unit rms, so the table is right. The height of the picture grows evenly
  with the angle: 1.107 at 40 degrees, 0.98 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
