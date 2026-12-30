# Wide-angle camera lens without ghost images, f/2.2, example 5

- lens: US8873167B2/example-5
- source: US8873167B2
- example: Example 5, Table 5a and 5b, in text.md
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
| 1 | 14.913 | 1 | 1.729 / 54.669 |  |
| 2 | 3.252 | 2.082 | air |  |
| 3 | 30 | 0.7 | 1.535 / 56.197 | asphere |
| 4 | 2.348 | 1.499 | air | asphere |
| 5 | 25 | 2.97 | 1.923 / 20.882 |  |
| 6 | -9.293 | 0.836 | air |  |
| 7 | infinity | 0.725 | air | aperture stop |
| 8 | 5.456 | 2.314 | 1.883 / 40.807 |  |
| 9 | -2.3 | 0.5 | 1.923 / 20.882 |  |
| 10 | -59.562 | 0.186 | air |  |
| 11 | infinity | 1.32 | 1.535 / 56.197 | asphere |
| 12 | -2.572 | 2.242 | air | asphere |
| 13 | infinity | 0.55 | 1.516 / 64.115 | filter or cover glass |
| 14 | infinity | 0.075 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.5098E-03 | -3.4732E-04 | -4.8067E-05 | 2.9498E-06 |
| 4 | 0 | 1.5674E-03 | 2.6953E-03 | -1.1724E-03 | 0 |
| 11 | 0 | -2.6439E-02 | 4.8247E-03 | 0 | 0 |
| 12 | 0 | 3.6362E-03 | 1.9682E-04 | 7.9842E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.063 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.075 | mm | 0.028 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.38, calculated 1.323. The text gives the same number for
  examples 3, 4, 5 and 9, but it fits example 4 only. The table is right, for the picture is sharp
  at the printed place over the whole field.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 0.8,
  1.0, 2.2 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 0.963 at 40 degrees, 1.04 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
