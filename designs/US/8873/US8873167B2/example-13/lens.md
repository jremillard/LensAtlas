# Wide-angle camera lens without ghost images, f/2.2, example 13

- lens: US8873167B2/example-13
- source: US8873167B2
- example: Example 13, Table 13a and 13b, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4
- f_number: 2.2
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.484 | 1 | 1.73 / 49.59 |  |
| 2 | 4.276 | 3.5 | air |  |
| 3 | -10.009 | 1 | 1.534 / 56.20 | asphere |
| 4 | 4.029 | 1.618 | air | asphere |
| 5 | infinity | 2.5 | 1.847 / 23.8 |  |
| 6 | -7.86 | 5.087 | air |  |
| 7 | infinity | 1.093 | air | aperture stop |
| 8 | 3.06 | 2.21 | 1.535 / 56.20 | asphere |
| 9 | -2.3 | 1.816 | 1.633 / 23.33 |  |
| 10 | -4.342 | 2.8 | air | asphere |
| 11 | infinity | 0.4 | 1.516 / 64.12 | filter or cover glass |
| 12 | infinity | 0.127 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.03E-03 | -1.79E-04 | 3.111E-06 |
| 4 | 0 | 1.12E-03 | -3.83E-04 | 0 |
| 8 | 0 | -9.98E-04 | 6.19E-04 | 0 |
| 10 | 0 | 8.01E-03 | 2.14E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.017 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.127 | mm | 0.074 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.4, calculated 1.385. It is printed with one digit behind the
  point. The table is right, for the picture is sharp at the printed place over the whole field.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 4.0,
  3.9, 2.1 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 0.993 at 40 degrees, 1.03 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
