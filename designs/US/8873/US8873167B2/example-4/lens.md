# Wide-angle camera lens without ghost images, f/2.2, example 4

- lens: US8873167B2/example-4
- source: US8873167B2
- example: Example 4, Table 4a and 4b, in text.md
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
| 1 | 11.331 | 0.8 | 1.773 / 49.613 |  |
| 2 | 3.435 | 2.103 | air |  |
| 3 | 39.2 | 0.7 | 1.535 / 56.197 | asphere |
| 4 | 2.305 | 2.592 | air | asphere |
| 5 | infinity | 1.897 | 1.847 / 23.791 |  |
| 6 | -5.117 | 0.624 | air |  |
| 7 | infinity | 0.929 | air | aperture stop |
| 8 | 12.9 | 1.976 | 1.883 / 40.807 |  |
| 9 | -2.2 | 0.4 | 1.923 / 20.882 |  |
| 10 | infinity | 0.155 | air |  |
| 11 | 15.366 | 1.492 | 1.535 / 56.197 | asphere |
| 12 | -2.786 | 2.829 | air | asphere |
| 13 | infinity | 0.4 | 1.516 / 64.115 | filter or cover glass |
| 14 | infinity | 0.066 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.8044E-03 | -2.3557E-04 | -1.0578E-05 | 6.7819E-07 |
| 4 | 0 | 4.0596E-03 | 2.6348E-03 | -2.7771E-04 | 0 |
| 11 | 0 | -1.5301E-02 | 2.5565E-03 | 0 | 0 |
| 12 | 0 | 4.1738E-03 | -7.6123E-04 | 4.7045E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.066 | mm | 0.008 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 2.1,
  2.4, 1.8 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 0.990 at 40 degrees, 1.02 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
