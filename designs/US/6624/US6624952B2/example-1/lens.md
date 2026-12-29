# Rear projection lens with a prism that folds the light, 13.03 mm F/2.5, example 1

- lens: US6624952B2/example-1
- source: US6624952B2
- example: Example 1, Tables 1 and 2, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.0264
- f_number: 2.5
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a thin rear projection television, by Minolta. A big prism between the front
and the rear lenses turns the light to the side, so that the set can be flat. A second prism joins
or separates the light at the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.48834 | 6.0006 | 1.49140/57.82 | asphere |
| 2 | 29.96838 | 19.7061 | air | asphere |
| 3 | 161.19465 | 3 | 1.74250/52.47 |  |
| 4 | 25.98577 | 15.9615 | air |  |
| 5 | infinity | 58.3635 | 1.51680/64.20 | prism that turns the light |
| 6 | infinity | 1.9959 | air |  |
| 7 | 52.71648 | 9.594 | 1.71736/29.50 |  |
| 8 | -154.22228 | 5.2871 | air |  |
| 9 | infinity | 18.0934 | air | stop |
| 10 | -73.61986 | 2.7387 | 1.49140/57.82 | asphere |
| 11 | -99.55909 | 2.3085 | air | asphere |
| 12 | 77.27975 | 9.253 | 1.49310/83.58 |  |
| 13 | -30.57623 | 0.2 | air |  |
| 14 | -43.15452 | 3.8736 | 1.75000/25.14 |  |
| 15 | 33.96243 | 0.0301 | 1.51400/42.83 |  |
| 16 | 33.96243 | 18.3623 | 1.51680/64.20 |  |
| 17 | -54.57192 | 0.2 | air |  |
| 18 | 84.69408 | 7.4923 | 1.66998/39.23 |  |
| 19 | -84.70589 | 1.6 | air |  |
| 20 | infinity | 0.3 | 1.51680/64.20 |  |
| 21 | infinity | 29.33 | 1.66998/63.18 |  |
| 22 | infinity | 5 | air |  |
| 23 | infinity | 2.6 | 1.51680/64.20 |  |
| 24 | infinity | 2.727139 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -9.76522 | 3.86082E-06 | -9.35113E-10 | 6.63642E-14 | 9.63688E-17 | -1.62059E-20 |
| 2 | -2.03211 | 8.11718E-06 | 3.02295E-09 | -3.42268E-12 | 1.90515E-13 | -7.92054E-17 |
| 10 | 5.48721 | 5.32928E-06 | 4.15957E-09 | -1.90724E-10 | 1.90515E-13 | -7.92054E-17 |
| 11 | 4.68815 | 1.6628E-05 | 8.8878E-09 | -1.48671E-10 | 1.30268E-13 | 1.56883E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.0264 | mm | 0.0521 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: for the lens at surface 7 the patent repeats the glass of the prism in front of it
  (1.51680, 64.20). With that the focal length is 12.39 (printed 13.026) and the light does not come
  to a point. With 1.71736 (29.50), the glass of the same lens in example 6, the focal length is
  13.024 and all rays meet within 0.005 mm. So this glass is a well supported guess.
- The largest angle of view is printed as 50.5 degrees. The chip is not centered on the axis, so
  this is the angle on one side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- Example 5 is not listed: there the front lens unit and the prism are tilted a little against the
  rear unit.
- The distance from the screen is not printed. The last thickness is calculated for a far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
