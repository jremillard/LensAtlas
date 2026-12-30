# Wide-angle camera lens without ghost images, f/2.3, example 9

- lens: US8873167B2/example-9
- source: US8873167B2
- example: Example 9, Table 9a and 9b, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.3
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
| 1 | 13.28 | 1 | 1.72 / 50.35 |  |
| 2 | 3.52 | 2.54 | air |  |
| 3 | -9.89 | 1 | 1.53 / 56.2 | asphere |
| 4 | 2.2 | 2.89 | air | asphere |
| 5 | 6.44 | 1.75 | 1.70 / 41.14 |  |
| 6 | -5.37 | 0.1 | air |  |
| 7 | infinity | 1.38 | air | aperture stop |
| 8 | 7.05 | 2.25 | 1.73 / 54.7 |  |
| 9 | -2.44 | 0.5 | 1.92 / 20.9 |  |
| 10 | infinity | 0.1 | air |  |
| 11 | 7.4 | 1.86 | 1.53 / 56.2 | asphere |
| 12 | -4.54 | 2 | air | asphere |
| 13 | infinity | 0.4 | 1.52 / 64.1 | filter or cover glass |
| 14 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.339E-02 | -1.621E-03 | 8.889E-05 | -1.978E-06 |
| 4 | 0 | 1.561E-02 | 4.859E-03 | -1.403E-03 | 0 |
| 11 | -48.118 | 0 | -4.941E-04 | 0 | 0 |
| 12 | 0 | -1.826E-03 | 1.318E-03 | -1.37E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.072 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.125 | mm | 0.014 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.38, calculated 1.445. The text gives the same number for
  examples 3, 4, 5 and 9, but it fits example 4 only. The table is right, for the picture is sharp
  at the printed place over the whole field.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 0.3,
  1.2, 0.9 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 1.017 at 40 degrees, 1.01 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
