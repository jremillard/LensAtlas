# Wide-angle camera lens without ghost images, f/2.4, example 12

- lens: US8873167B2/example-12
- source: US8873167B2
- example: Example 12, Table 12, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.0
- f_number: 2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with a very wide view for small cameras, from the patent "Wide-angle lenses with reduced
ghost reflections". Its curves are chosen so that light thrown back between the lenses and the
sensor is not brought to a focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.86 | 1.8 | 1.487 / 70.420 |  |
| 2 | 8.813 | 6.761 | air |  |
| 3 | -53.965 | 1.4 | 1.618 / 63.417 |  |
| 4 | 8.745 | 6.559 | air |  |
| 5 | 20.799 | 3.5 | 1.806 / 33.287 |  |
| 6 | -54.422 | 6.94 | air |  |
| 7 | infinity | 0.302 | air | aperture stop |
| 8 | -37.799 | 1.75 | 1.788 / 47.508 |  |
| 9 | -15.34 | 0.1 | air |  |
| 10 | 81.215 | 4 | 1.618 / 63.417 |  |
| 11 | -7.678 | 1 | 1.847 / 23.791 |  |
| 12 | -25.705 | 6.139 | air |  |
| 13 | 35.226 | 3 | 1.618 / 63.417 |  |
| 14 | -35.226 | 9.4 | air |  |
| 15 | infinity | 1 | 1.517 / 64.212 | filter or cover glass |
| 16 | infinity | 1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.028 | printed | text |
| bf | paraxial image distance from the last surface |  | 1 | mm | 0.091 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 3.1,
  2.8, 1.7 thousandths of a unit rms, so the table is right. The height of the picture grows evenly
  with the angle: 4.795 at 40 degrees, 0.98 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
