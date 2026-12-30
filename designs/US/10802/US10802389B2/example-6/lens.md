# Projection system with an image inside, 16 lenses, f/2

- lens: US10802389B2/example-6
- source: US10802389B2
- example: Example 6, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.96
- f_number: 2
- half_field_deg: 71.2
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 16 lenses make a real image of the
display inside. The front lenses enlarge it on the screen, about 108 to 171 times. 5 surfaces are
aspheric. All faces share one axis; only one half of the field is used. The table gives 3 screen
distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.5 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.9), (0, 11.8).
- Image: the screen, at the last thickness.

| position | d21 | d28 | d32 | d34 |
|---|---|---|---|---|
| 1 | 0.891 | 1.25 | 13.989 | 500 |
| 2 | 0.964 | 1.149 | 14.017 | 411.8 |
| 3 | 0.8 | 1.157 | 13.922 | 662 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25.91 | 1.5168 / 64.2 | plane plate |
| 2 | infinity | 1 | air |  |
| 3 | 43.41 | 7.83 | 1.85896 / 22.7 |  |
| 4 | -67.288 | 0.192 | air |  |
| 5 | 27.535 | 8.5 | 1.497 / 81.5 |  |
| 6 | -36.11 | 1.2 | 1.85896 / 22.7 |  |
| 7 | 20 | 7 | 1.497 / 81.5 |  |
| 8 | -109.788 | 15.101 | air |  |
| 9 | infinity | 18.465 | air | stop |
| 10 | 109.217 | 4.5 | 1.6968 / 55.5 |  |
| 11 | -42.015 | 5.313 | air | asphere |
| 12 | -16.41 | 1.5 | 1.78472 / 25.7 |  |
| 13 | -2408.092 | 14.086 | air |  |
| 14 | -68.481 | 8.5 | 1.834 / 37.2 |  |
| 15 | -31.651 | 0.1 | air |  |
| 16 | 105.227 | 7.4 | 1.883 / 40.8 |  |
| 17 | -263.323 | 28.003 | air |  |
| 18 | infinity | 69 | air |  |
| 19 | infinity | 23 | air |  |
| 20 | 90.436 | 5 | 1.50941 / 55.9 | asphere |
| 21 | -101.443 | d21 | air | asphere |
| 22 | 44.575 | 15.44 | 1.497 / 81.5 |  |
| 23 | -75.925 | 0.1 | air |  |
| 24 | 30.268 | 10.893 | 1.497 / 81.5 |  |
| 25 | 96.326 | 0.1 | air |  |
| 26 | 25 | 14.2 | 1.618 / 63.3 |  |
| 27 | -49.779 | 1.2 | 1.84666 / 23.8 |  |
| 28 | 71.453 | d28 | air |  |
| 29 | 18.443 | 3.789 | 1.497 / 81.5 |  |
| 30 | 22.46 | 13.277 | air |  |
| 31 | -11.569 | 2 | 1.603 / 65.4 |  |
| 32 | -37.635 | d32 | air |  |
| 33 | -21.513 | 2.771 | 1.50941 / 55.9 | asphere |
| 34 | 262.355 | d34 | air | asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 11 | -1 | 0 | -8.8082E-06 | 0 | -4.503E-08 | 1.2364E-10 | -1.0754E-12 |
| 20 | 0 | 0 | 3.8303E-06 | 0 | -5.0305E-10 | -7.6798E-12 | 0 |
| 21 | 6.7802 | 0 | 3.5749E-05 | 0 | -1.7894E-08 | -6.5626E-13 | 0 |
| 33 | -1.19846 | -3.887E-04 | 3.0711E-05 | -5.4961E-07 | 2.977E-09 | 0 | 0 |
| 34 | 0 | -2.8773E-04 | -7.115E-07 | 1.4788E-07 | -2.544E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) | position 1 | 3.96 | mm | 0.0158 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- Two flat mirrors fold the light between the lenses and the curved mirror. They are left out here:
  the path is drawn straight, with the same distances, and the signs behind each mirror are turned.
- The table prints a half angle of view of 71.2 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.8 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
