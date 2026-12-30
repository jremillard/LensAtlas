# Wide-angle camera lens without ghost images, f/2.9, example 6

- lens: US8873167B2/example-6
- source: US8873167B2
- example: Example 6, Table 6a and 6b, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 2.9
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
| 1 | 4.57 | 0.354 | 1.7292 / 54.67 |  |
| 2 | 1.41 | 0.885 | air |  |
| 3 | 11.01 | 0.312 | 1.5346 / 56.20 | asphere |
| 4 | 1.06 | 0.491 | air | asphere |
| 5 | 3.36 | 1.729 | 1.9229 / 20.88 |  |
| 6 | infinity | 0.037 | air |  |
| 7 | infinity | 0.363 | air | aperture stop |
| 8 | 5.71 | 1.217 | 1.7292 / 54.67 |  |
| 9 | -1.22 | 0.183 | 1.9229 / 20.88 |  |
| 10 | -2.64 | 0.037 | air |  |
| 11 | infinity | 0.702 | 1.5346 / 56.20 | asphere |
| 12 | -1.93 | 0.551 | air | asphere |
| 13 | infinity | 0.184 | 1.5168 / 64.21 | filter or cover glass |
| 14 | infinity | 1.386 | air |  |
| 15 | infinity | 0.184 | 1.5164 / 64.12 | filter or cover glass |
| 16 | infinity | 0.195 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.6213E-03 | 3.3911E-03 | -6.9183E-03 | 2.3388E-03 |
| 4 | 0 | -4.8284E-02 | -8.7859E-02 | 5.161E-02 | -9.9487E-02 |
| 11 | 0 | -3.7973E-02 | -2.6593E-03 | 0 | 0 |
| 12 | 0 | 6.5694E-03 | -9.0537E-04 | 4.1384E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.195 | mm | 0.001 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the focal length.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 0.3,
  0.3, 0.2 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 0.716 at 40 degrees, 1.02 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
