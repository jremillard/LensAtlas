# Compact projection lens f/1.58, 21 mm

- lens: US8995062B2/example-1
- source: US8995062B2
- example: Tables 1 to 3 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.244
- f_number: 1.581386
- wavelength_um: 0.5876
- reading: AI

## Description

Compact projection lens for liquid crystal on silicon displays, six lenses, prism and field lens. By
3M Innovative Properties Company, from the patent "Projection lens for projection display systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 933 from surface 1.
- Stop: surface 5.
- Aperture: 9.9 mm diameter at the stop.
- Field: image heights up to 7.11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.48539 | 5.23 | 1.8348 / 42.7 | S-LAH55, element 1 |
| 2 | 83.58183 | 0.79 | air |  |
| 3 | 71.37804 | 1.47 | 1.48749 / 70.23 | S-FSL5, element 2 |
| 4 | 7.748367 | 6.3 | air |  |
| 5 | infinity | 2.2 | air | stop |
| 6 | -9.242815 | 1.21 | 1.84665 / 23.77 | S-TIH53, element 3 |
| 7 | 20.02491 | 5.97 | 1.8348 / 42.7 | S-LAH55, cemented, element 4 |
| 8 | -16.7116 | 0.53 | air |  |
| 9 | 126.4536 | 5.45 | 1.8348 / 42.7 | S-LAH55, element 5 |
| 10 | -23.38616 | 0.349776 | air |  |
| 11 | 33.55407 | 6.57 | 1.53116 / 56 | E48R, element 6, asphere |
| 12 | -345.65 | 2.215 | air | asphere |
| 13 | infinity | 17.5 | 1.5168 / 64.17 | BK7, element 7 |
| 14 | infinity | 0.08 | air |  |
| 15 | infinity | 3.63 | 1.5445 / 55.9 | APL5514ML, element 8 |
| 16 | -24.38642 | 2 | air | asphere |
| 17 | infinity | 0.7013211 | 1.51633 / 64.12 | S-BSL7, element 9 |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 7.414647 | 6.7935284E-07 | -8.2337152E-07 | 1.9695232E-08 | -2.9281562E-10 | 2.1699396E-12 | -6.9322994E-15 |
| 12 | 0 | 4.3682923E-05 | -5.4593537E-07 | 1.5209052E-08 | -2.1390045E-10 | 1.6428553E-12 | -5.1973996E-15 |
| 16 | -431.4725 | -9.9371387E-04 | 6.1908039E-05 | -2.0665653E-06 | 3.9019349E-08 | -3.8642184E-10 | 1.5582046E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.244 | mm | 0.13 | printed | Tables 1 to 3 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.25 | printed | Tables 1 to 3 in text.md |
| m | magnification | object at the printed distance | -0.02230531 |  | 0.00013 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values hold at 525 nm. With the catalog glasses at 525 nm the calculation gives them
  to four digits: focal length 21.244 mm, magnification -0.0223053. The table here has the index at
  the d line, so the focal length is slightly longer.
- The object is the screen, the image is the display. The table names glasses and plastics; the
  numbers come from the makers' catalogs.
- APL5514ML is a plastic of Mitsui; index 1.5445, Abbe number 55.9.
- The table was read by an AI from the text of the patent and traced before it was taken.
