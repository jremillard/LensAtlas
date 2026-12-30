# Compact projection lens f/1.61, 21 mm

- lens: US8995062B2/example-3
- source: US8995062B2
- example: Tables 7 to 9 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.17078
- f_number: 1.610166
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
| 1 | 16.92829 | 4.24386 | 1.8348 / 42.7 | S-LAH55, element 1 |
| 2 | 60.21584 | 2.929387 | air |  |
| 3 | 40.40174 | 1.5 | 1.48749 / 70.23 | S-FSL5, element 2 |
| 4 | 7.474034 | 5.820551 | air |  |
| 5 | infinity | 2.494573 | air | stop |
| 6 | -9.536645 | 1.416593 | 1.84665 / 23.77 | S-TIH53, element 3 |
| 7 | 17.77457 | 6.397807 | 1.8348 / 42.7 | S-LAH55, cemented, element 4 |
| 8 | -14.68224 | 0.524664 | air |  |
| 9 | 29.49231 | 6.843086 | 1.8348 / 42.7 | S-LAH55, element 5 |
| 10 | -31.83892 | 0.349776 | air |  |
| 11 | 20.28873 | 2.098468 | 1.53116 / 56 | E48R, element 6, asphere |
| 12 | 15.9781 | 3.304574 | air | asphere |
| 13 | infinity | 17.5 | 1.5168 / 64.17 | BK7, element 7 |
| 14 | infinity | 1 | air |  |
| 15 | 16.76973 | 3.63 | 1.58913 / 61.24 | N-SK5, element 8 |
| 16 | 41.12506 | 1.4 | air |  |
| 17 | infinity | 0.7 | 1.51633 / 64.12 | S-BSL7, element 9 |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 1.988726 | -5.2176515E-05 | 4.676203E-08 | 3.3210721E-10 | -1.3580064E-10 | 1.1674497E-12 | -5.0372652E-15 |
| 12 | 0 | 7.2446E-06 | 6.633185E-07 | -2.6198413E-09 | -9.2207049E-11 | 9.1436803E-13 | -5.9069863E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.17078 | mm | 0.13 | printed | Tables 7 to 9 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.25 | printed | Tables 7 to 9 in text.md |
| m | magnification | object at the printed distance | -0.01322451 |  | 7.9e-05 | printed | Tables 7 to 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values hold at 525 nm. With the catalog glasses at 525 nm the calculation gives them
  to four digits: focal length 21.1708 mm, magnification -0.0132245. The table here has the index at
  the d line, so the focal length is slightly longer.
- The object is the screen, the image is the display. The table names glasses and plastics; the
  numbers come from the makers' catalogs.
- The table was read by an AI from the text of the patent and traced before it was taken.
