# Wide-angle camera lens without ghost images, f/2.9, example 11

- lens: US8873167B2/example-11
- source: US8873167B2
- example: Example 11, Table 11a and 11b, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 2.9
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
| 1 | 11.25 | 1 | 1.73 / 54.67 |  |
| 2 | 4.161 | 3 | air |  |
| 3 | -22.981 | 1 | 1.54 / 56.20 | asphere |
| 4 | 3.163 | 0.949 | air | asphere |
| 5 | 8.614 | 3.446 | 1.923 / 20.882 |  |
| 6 | -100.33 | 1.023 | air |  |
| 7 | infinity | 0.892 | air | aperture stop |
| 8 | 16.438 | 3.491 | 1.729 / 54.67 |  |
| 9 | -3.333 | 0.5 | 1.923 / 20.882 |  |
| 10 | -7.066 | 0.1 | air |  |
| 11 | infinity | 1.918 | 1.53 / 56.2 | asphere |
| 12 | -5.212 | 5.5 | air | asphere |
| 13 | infinity | 0.5 | 1.516 / 64.112 | filter or cover glass |
| 14 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.12E-03 | -1.581E-04 | 5.724E-06 | -7.703E-08 |
| 4 | 0 | -3.09E-04 | 1.417E-06 | -5.268E-05 | 0 |
| 11 | 0 | -1.64E-03 | -2.525E-05 | 0 | 0 |
| 12 | 0 | 5.06E-04 | -7.576E-06 | 1.783E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.017 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.5 | mm | 0.135 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `bf` is printed 0.5, calculated 0.62; the picture is evenly blurred by 0.01
  mm at the printed place. The plastic is printed with two digits only (1.54 and 1.53).
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 9.2,
  8.8, 7.4 thousandths of a unit rms. The height of the picture grows evenly with the angle: 1.945
  at 40 degrees, 1.02 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
