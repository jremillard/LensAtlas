# Wide-angle camera lens without ghost images, f/2.2, example 3

- lens: US8873167B2/example-3
- source: US8873167B2
- example: Example 3, Table 3a and 3b, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.2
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.165 | 0.8 | 1.788 / 47.508 |  |
| 2 | 3.5 | 2.201 | air |  |
| 3 | 188.543 | 0.7 | 1.535 / 56.197 | asphere |
| 4 | 2.297 | 2.191 | air | asphere |
| 5 | infinity | 2.258 | 1.847 / 23.791 |  |
| 6 | -4.925 | 0.795 | air |  |
| 7 | infinity | 0.653 | air | aperture stop |
| 8 | 27.946 | 1.953 | 1.883 / 40.807 |  |
| 9 | -2.2 | 0.4 | 1.923 / 20.882 |  |
| 10 | infinity | 0.106 | air |  |
| 11 | 15 | 1.591 | 1.535 / 56.197 | asphere |
| 12 | -2.534 | 3.172 | air | asphere |
| 13 | infinity | 0.4 | 1.516 / 64.115 | filter or cover glass |
| 14 | infinity | 0.065 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.5903E-03 | -5.6318E-04 | 1.4416E-05 |
| 4 | 0 | 8.5372E-03 | 1.3396E-03 | 0 |
| 11 | 0 | -1.3492E-02 | -7.3674E-04 | 0 |
| 12 | 0 | 3.3931E-03 | -6.3273E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.028 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.065 | mm | 0.037 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.38, calculated 1.405. The text gives the same number for
  examples 3, 4, 5 and 9, but it fits example 4 only. The table is right, for the picture is sharp
  at the printed place over the whole field.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 1.7,
  1.5, 0.6 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 0.997 at 40 degrees, 1.02 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
