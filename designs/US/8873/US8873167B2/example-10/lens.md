# Wide-angle camera lens without ghost images, f/2.3, example 10

- lens: US8873167B2/example-10
- source: US8873167B2
- example: Example 10, Table 10a and 10b, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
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
| 1 | 12.91 | 1 | 1.77 / 49.61 |  |
| 2 | 3.496 | 3.05 | air |  |
| 3 | -4.086 | 0.8 | 1.53 / 56.2 | asphere |
| 4 | 2.51 | 1.024 | air | asphere |
| 5 | 5.457 | 1.75 | 1.847 / 23.79 |  |
| 6 | -16.95 | 1.811 | air |  |
| 7 | infinity | 0.206 | air | aperture stop |
| 8 | 2.872 | 2.25 | 1.517 / 64.21 |  |
| 9 | -2.5 | 0.5 | 1.847 / 23.791 |  |
| 10 | infinity | 0.1 | air |  |
| 11 | 4.041 | 1.607 | 1.53 / 56.2 | asphere |
| 12 | -2.684 | 2.376 | air | asphere |
| 13 | infinity | 0.4 | 1.52 / 64.1 | filter or cover glass |
| 14 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.09E-02 | -2.75E-03 | 2.66E-04 | -1.387E-05 | 3.11E-07 |
| 4 | 0 | 8.85E-03 | -1.2E-03 | -2.93E-04 | 0 | 0 |
| 11 | -12.906 | 0 | 1.715E-03 | 0 | 0 | 0 |
| 12 | 0 | 1.185E-02 | 4.205E-04 | 8.997E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.014 | printed | text |
| bf | paraxial image distance from the last surface |  | 0.125 | mm | 0.006 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 11, -12.906, stands in the text of Table 10a and not in Table 10b.
  Without it the picture is blurred over 0.01 to 0.05 mm.
- Traced with 80 % of the aperture, points at 0, 20 and 40 degrees are blurred over 2.6, 3.1 and 2.5
  thousandths of a millimeter rms, so the table with all aspheric terms is right. The height of the
  picture is 0.941 at 40 degrees, 1.03 times focal length times angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
