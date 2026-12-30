# Lens in the form of a ball with a negative lens in front, 190 degrees

- lens: US10185134B2/table-3
- source: US10185134B2
- example: Table 3 in text.md
- type: wide angle lens, ball lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A negative lens in front of a ball lens widens the field to 190 degrees. A thin air gap around the
core acts as the stop for every direction. By The Regents of the University of California, from the
patent "Total internal reflection aperture stop imaging".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given as one surface.
- F-number 2.5 (printed for the ball lens).
- Half field: 95 degrees.
- Image: surface 17, sphere with the radius -5.908.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.336 | 3.537 | 1.7885 / 25.75 | SF11, element 1, asphere |
| 2 | 20.885 | 0.01 | 1.56 / 43 | glue NOA61 |
| 3 | 20.875 | 1.419 | 1.5938 / 61.38 | P-SK50, element 2 |
| 4 | 7.075 | 3 | air |  |
| 5 | 3.384 | 1.007 | 1.5145 / 66.22 | C500, element 3 |
| 6 | 2.377 | 0.077 | air |  |
| 7 | 2.3 | 1.1 | 1.883 / 40.76 | S-LAH58, element 4 |
| 8 | 1.2 | 0.005 | air | layer that acts as the stop by total reflection |
| 9 | 1.195 | 2.39 | 1.713 / 53.83 | N-LAK8, element 5 |
| 10 | -1.195 | 0.01 | 1.56 / 43 | glue NOA61 |
| 11 | -1.205 | 1.348 | 2.0033 / 28.27 | S-LAH79, element 6 |
| 12 | -2.553 | 0.249 | air |  |
| 13 | -2.802 | 1.009 | 1.5111 / 60.4 | K7, element 7 |
| 14 | -3.811 | 1.26 | air |  |
| 15 | -4.898 | 1 | 1.54 | GG435, element 8 |
| 16 | -5.898 | 0.01 | 1.56 / 43 | glue NOA61, to the image |
| 17 | -5.908 |  |  | image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.0115 | 2.8555E-05 | -8.831E-12 | 3.9646E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object at infinity | 0.01 | mm | 0.05 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index 1.8229 for S-LAH58 (surface 7). The catalog index of this glass is
  1.88300, with the same Abbe number 40.76. With it the rays of every field angle from 0 to 80
  degrees meet on the image sphere within 0.01 to 0.02 degrees; with 1.8229 the image lies 0.40 in
  front of the sphere. So 1.883 is used here.
- The index of GG435 (surface 15) is not printed; 1.54 is used. This filter plate has nearly no
  effect.
- The text names a focal length of 6 for the ball lens alone. Calculated 4.48 for surfaces 5 to 16,
  so that number is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
