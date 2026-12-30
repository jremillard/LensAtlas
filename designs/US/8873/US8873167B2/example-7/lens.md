# Wide-angle camera lens without ghost images, f/2.8, example 7

- lens: US8873167B2/example-7
- source: US8873167B2
- example: Example 7, Table 7a and 7b, in text.md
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
| 1 | 5.94 | 0.271 | 1.73 / 54.7 |  |
| 2 | 1.43 | 1.001 | air |  |
| 3 | 18.4 | 0.457 | 1.53 / 56.2 | asphere |
| 4 | 1.09 | 0.39 | air | asphere |
| 5 | 2.41 | 1.645 | 1.85 / 23.8 |  |
| 6 | -177.02 | 0.056 | air |  |
| 7 | infinity | 0.416 | air | aperture stop |
| 8 | 5.24 | 1.256 | 1.73 / 54.7 |  |
| 9 | -1.22 | 0.184 | 1.92 / 20.9 |  |
| 10 | -2.78 | 0.037 | air |  |
| 11 | -36.8 | 0.685 | 1.53 / 56.2 | asphere |
| 12 | -1.91 | 0.552 | air | asphere |
| 13 | infinity | 0.184 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 1.32 | air |  |
| 15 | infinity | 0.184 | 1.52 / 64.1 | filter or cover glass |
| 16 | infinity | 0.195 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.3957E-02 | -2.0286E-02 | 3.5175E-04 | 1.2608E-03 |
| 4 | 0 | -2.1935E-02 | -2.2624E-02 | -1.0886E-01 | 0 |
| 11 | 0 | -3.2137E-02 | -5.2389E-03 | 0 | 0 |
| 12 | 0 | 1.3074E-02 | -1.8832E-03 | 3.5945E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.195 | mm | 0.005 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the focal length.
- Traced in space with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 1.2,
  1.2, 1.0 thousandths of a unit rms, so the table with all aspheric terms is right. The height of
  the picture grows evenly with the angle: 0.723 at 40 degrees, 1.03 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
