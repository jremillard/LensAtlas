# Wide-angle camera lens without ghost images, f/2.8, example 8

- lens: US8873167B2/example-8
- source: US8873167B2
- example: Example 8, Table 8a and 8b, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 2.8
- half_field_deg: 72.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with a very wide view of 145 degrees for small cameras, from the patent "Wide-angle lenses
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
- Half field: 72.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.62 | 0.43 | 1.73 / 54.7 |  |
| 2 | 1.37 | 0.9 | air |  |
| 3 | 8.05 | 0.27 | 1.53 / 56.2 | asphere |
| 4 | 1.04 | 0.5 | air | asphere |
| 5 | 3.36 | 1.65 | 1.92 / 20.9 |  |
| 6 | infinity | 0.06 | air |  |
| 7 | infinity | 0.36 | air | aperture stop |
| 8 | 5.69 | 1.21 | 1.73 / 54.7 |  |
| 9 | -1.22 | 0.18 | 1.92 / 20.9 |  |
| 10 | -2.63 | 0.04 | air |  |
| 11 | infinity | 0.7 | 1.53 / 56.2 | asphere |
| 12 | -1.93 | 0.55 | air | asphere |
| 13 | infinity | 0.18 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 1.37 | air |  |
| 15 | infinity | 0.18 | 1.52 / 64.1 | filter or cover glass |
| 16 | infinity | 0.19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.8447E-02 | 2.7459E-02 | -2.0662E-02 | 5.6636E-03 |
| 4 | 0 | -8.2438E-02 | -8.4727E-02 | 7.059E-02 | -1.2894E-01 |
| 11 | 0 | -3.8285E-02 | -2.6958E-03 | 0 | 0 |
| 12 | 0 | 6.6234E-03 | -9.178E-04 | 4.2182E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.19 | mm | 0.016 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the focal length.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 0.9,
  1.2, 1.1 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 0.713 at 40 degrees, 1.02 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
