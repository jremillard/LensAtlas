# Compact projection lens f/1.63, 21 mm

- lens: US8995062B2/example-2
- source: US8995062B2
- example: Tables 4 to 6 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.14048
- f_number: 1.626844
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

- Object at a distance of 1581.9 from surface 1.
- Stop: surface 5.
- Aperture: 9.66 mm diameter at the stop.
- Field: image heights up to 7.11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.63376 | 4.14386 | 1.8348 / 42.7 | S-LAH55, element 1 |
| 2 | 64.48508 | 2.929387 | air |  |
| 3 | 72.45859 | 1.115806 | 1.48749 / 70.23 | S-FSL5, element 2 |
| 4 | 8.037915 | 6.469202 | air |  |
| 5 | infinity | 2.291551 | air | stop |
| 6 | -10.35458 | 1.416593 | 1.84665 / 23.77 | S-TIH53, element 3 |
| 7 | 19.53878 | 6.397807 | 1.8348 / 42.7 | S-LAH55, cemented, element 4 |
| 8 | -17.31482 | 0.524664 | air |  |
| 9 | 44.97558 | 4.543756 | 1.8348 / 42.7 | S-LAH55, element 5 |
| 10 | -38.04864 | 0.349776 | air |  |
| 11 | 118.126 | 5 | 1.53116 / 56 | E48R, element 6, asphere |
| 12 | -34.68758 | 3.38295 | air | asphere |
| 13 | infinity | 17.5 | 1.5168 / 64.17 | BK7, element 7 |
| 14 | infinity | 0.08 | air |  |
| 15 | infinity | 3.63 | 1.5229 / 58.5 | B270, element 8 |
| 16 | -32.322 | 2 | air | asphere |
| 17 | infinity | 0.7 | 1.51633 / 64.12 | S-BSL7, element 9 |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 79.18065 | -5.3345517E-06 | -1.4650323E-07 | 7.6612097E-09 | -1.0710697E-10 | 8.5329239E-13 | -2.6299795E-15 |
| 12 | 0 | 2.0717513E-05 | 6.6712267E-08 | 3.2677404E-09 | -4.8692405E-11 | 5.4074158E-13 | -1.9477399E-15 |
| 16 | -154.734 | 3.519E-05 | 5.9947818E-07 | -5.1800869E-09 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.14048 | mm | 0.13 | printed | Tables 4 to 6 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.25 | printed | Tables 4 to 6 in text.md |
| m | magnification | object at the printed distance | -0.01320024 |  | 7.9e-05 | printed | Tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values hold at 525 nm. With the catalog glasses at 525 nm the calculation gives them
  to four digits: focal length 21.1405 mm, magnification -0.0132002. The table here has the index at
  the d line, so the focal length is slightly longer.
- The object is the screen, the image is the display. The table names glasses and plastics; the
  numbers come from the makers' catalogs.
- The table was read by an AI from the text of the patent and traced before it was taken.
