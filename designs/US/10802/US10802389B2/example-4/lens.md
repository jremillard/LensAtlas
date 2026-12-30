# Projection system with an image inside, 19 lenses, f/1.99

- lens: US10802389B2/example-4
- source: US10802389B2
- example: Example 4, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.96
- f_number: 1.99
- half_field_deg: 70.9
- numerical_aperture: 0.2513
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 19 lenses make a real image of the
display inside. The front lenses enlarge it on the screen, about 107 to 172 times. 6 surfaces are
aspheric. All faces share one axis; only one half of the field is used. The table gives 3 screen
distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.7 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.2513.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.6).
- Image: the screen, at the last thickness.

| position | d23 | d31 | d37 | d39 |
|---|---|---|---|---|
| 1 | 13.249 | 2.876 | 9.827 | 500 |
| 2 | 13.501 | 2.828 | 9.623 | 411.8 |
| 3 | 13.033 | 2.894 | 10.025 | 662 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25.91 | 1.5168 / 64.2 | plane plate |
| 2 | infinity | 1 | air |  |
| 3 | 46.242 | 6.5 | 1.84666 / 23.8 |  |
| 4 | -88.6 | 6.1 | air |  |
| 5 | 61.723 | 4.004 | 1.6779 / 55.3 |  |
| 6 | -84.388 | 0.1 | air |  |
| 7 | 26.936 | 5.423 | 1.497 / 81.5 |  |
| 8 | -33.25 | 1.2 | 1.84666 / 23.8 |  |
| 9 | 22.17 | 5.4 | air |  |
| 10 | -15.388 | 1.2 | 1.84666 / 23.8 |  |
| 11 | 35.744 | 5.743 | 1.757 / 47.8 |  |
| 12 | -20.876 | 6 | air |  |
| 13 | infinity | 37.22 | air | stop |
| 14 | -137.711 | 5.5 | 1.51633 / 64.1 |  |
| 15 | -46.489 | 19.4 | air |  |
| 16 | -723.365 | 3.5 | 1.85026 / 32.3 |  |
| 17 | -192.502 | 0.1 | air |  |
| 18 | 111.913 | 6 | 1.834 / 37.2 |  |
| 19 | 11449.858 | 35 | air |  |
| 20 | infinity | 80 | air |  |
| 21 | infinity | 20 | air |  |
| 22 | 14.606 | 13.098 | 1.51633 / 64.1 | asphere |
| 23 | -3444.687 | d23 | air | asphere |
| 24 | 479.065 | 2 | 1.85896 / 22.7 |  |
| 25 | 29.727 | 11 | 1.59522 / 67.7 |  |
| 26 | -51.015 | 0.1 | air |  |
| 27 | 20.308 | 6.906 | 1.497 / 81.5 |  |
| 28 | 50.51 | 0.2 | air |  |
| 29 | 15.716 | 8 | 1.497 / 81.5 |  |
| 30 | -72.826 | 1.2 | 1.8 / 29.8 |  |
| 31 | 34.078 | d31 | air |  |
| 32 | 58.134 | 10.466 | 1.801 / 35.0 |  |
| 33 | 2732.624 | 5.407 | air |  |
| 34 | -18.75 | 2 | 1.8322 / 40.1 | asphere |
| 35 | -20.94 | 2.671 | air | asphere |
| 36 | -11.097 | 2 | 1.92286 / 20.9 |  |
| 37 | -27.52 | d37 | air |  |
| 38 | -32.603 | 5 | 1.53116 / 56.0 | asphere |
| 39 | 26 | d39 | air | asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 22 | -0.83056 | 0 | -6.0885E-05 | 0 | 2.2021E-08 | 0 | 3.3464E-10 | 0 | -1.1791E-12 | 1.1035E-15 |
| 23 | 0 | 0 | -2.096E-05 | 0 | 7.9356E-08 | 0 | -1.2616E-10 | 0 | -8.8856E-14 | 2.3897E-16 |
| 34 | 3.61782 | 0 | -5.6942E-05 | 0 | -1.4915E-06 | 0 | 2.4781E-09 | 0 | -9.9726E-11 | 0 |
| 35 | 2.29596 | 0 | 2.7361E-05 | 0 | -8.3729E-07 | 0 | -1.4105E-09 | 0 | 2.7887E-11 | 0 |
| 38 | -10.43805 | -8.9438E-04 | 1.5704E-05 | 5.9605E-08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 39 | -18.28587 | -4.7878E-04 | 4.8796E-06 | 1.6251E-07 | -4.5075E-09 | -6.0249E-11 | 1.6968E-12 | 3.0882E-14 | -8.4813E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) | position 1 | 3.96 | mm | 0.0158 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- Two flat mirrors fold the light between the lenses and the curved mirror. They are left out here:
  the path is drawn straight, with the same distances, and the signs behind each mirror are turned.
- The table prints a half angle of view of 70.9 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.6 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
