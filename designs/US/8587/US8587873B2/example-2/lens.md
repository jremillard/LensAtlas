# Wide-angle projection lens f/1.54, 8.5 mm

- lens: US8587873B2/example-2
- source: US8587873B2
- example: Tables 4 to 6 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.533734
- f_number: 1.541341
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for liquid crystal on silicon displays, 11 elements with prism and field lens. By 3M
Innovative Properties Company, from the patent "Wide-angle projection lens for projection display
systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1581.9 from surface 1.
- Stop: surface 9.
- Aperture: 10.2 mm diameter at the stop.
- Field: image heights up to 7.11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.39568 | 2.654092 | 1.53116 / 56 | E48R, element 1, asphere |
| 2 | 7.792699 | 6 | air | asphere |
| 3 | 42.97717 | 2.665589 | 1.64049 / 60.08 | N-LAK21, element 2 |
| 4 | 13.56337 | 3.195455 | air |  |
| 5 | 25.75888 | 3 | 1.90679 / 21.39 | P-SF67, element 3 |
| 6 | -90.84121 | 3.488573 | 1.72 / 43.67 | S-LAM52, cemented, element 4 |
| 7 | -44.65395 | 2.290683 | 1.5588 / 62.53 | L-PHL2, cemented, element 5 |
| 8 | 187.893 | 6.298913 | air |  |
| 9 | infinity | 1.222442 | air | stop |
| 10 | -26.79933 | 1.853676 | 1.84665 / 23.77 | S-TIH53, element 6 |
| 11 | 18.17384 | 5.26255 | 1.717 / 47.91 | S-LAM3, cemented, element 7 |
| 12 | -16.63497 | 0.05295922 | air |  |
| 13 | 171.8864 | 4 | 1.8348 / 42.7 | S-LAH55, element 8 |
| 14 | -51.51854 | 0.1 | air |  |
| 15 | 23.83816 | 4.133519 | 1.48656 / 84.43 | N-FK51A, element 9 |
| 16 | -56.96615 | 1.61142 | air |  |
| 17 | infinity | 17.5 | 1.5168 / 64.14 | N-BK7, element 10 |
| 18 | infinity | 0.08 | air |  |
| 19 | infinity | 3.63 | 1.4883 / 58 | VH001, element 11 |
| 20 | -16.86296 | 2 | air | asphere |
| 21 | infinity | 0.7 | 1.51633 / 64.12 | S-BSL7, element 12 |
| 22 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.111658 | -7.5343876E-06 | 6.3058096E-08 | -1.482186E-09 | 9.7548956E-12 | -3.1755985E-14 | 3.1913846E-17 |
| 2 | -0.3972219 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | 0 | 7.5946205E-04 | -1.4937719E-05 | 3.8628325E-07 | -8.5121653E-09 | 1.1157475E-10 | -6.0077909E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 8.533734 | mm | 0.051 | printed | Tables 4 to 6 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.25 | printed | Tables 4 to 6 in text.md |
| m | magnification | object at the printed distance | -0.00534863 |  | 3.2e-05 | printed | Tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values hold at 525 nm. With the catalog glasses at 525 nm the calculation gives them
  to four digits: focal length 8.53373 mm, magnification -0.00534863. The table here has the index
  at the d line, so the focal length is slightly longer.
- The object is the screen, the image is the display. The table names glasses and plastics; the
  numbers come from the makers' catalogs.
- The glass VH001 is in no catalog at hand. Index 1.491 at 525 nm follows from the printed focal
  length and magnification; the Abbe number is a guess (58).
- The table was read by an AI from the text of the patent and traced before it was taken.
