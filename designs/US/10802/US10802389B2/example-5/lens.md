# Projection system with an image inside, 19 lenses, f/1.9

- lens: US10802389B2/example-5
- source: US10802389B2
- example: Example 5, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.96
- f_number: 1.9
- half_field_deg: 71.2
- numerical_aperture: 0.2632
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 19 lenses make a real image of the
display inside. The front lenses enlarge it on the screen, about 103 to 167 times. 6 surfaces are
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
- Stop: surface 13.
- Numerical aperture at the object 0.2632.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness.

| position | d25 | d34 | d38 | d40 |
|---|---|---|---|---|
| 1 | 8.115 | 5.884 | 15.291 | 480 |
| 2 | 8.273 | 5.965 | 15.052 | 391.8 |
| 3 | 8.083 | 5.745 | 15.462 | 642 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25.91 | 1.5168 / 64.2 | plane plate |
| 2 | infinity | 1 | air |  |
| 3 | 29.517 | 5.484 | 1.85896 / 22.7 |  |
| 4 | 88.151 | 2.995 | air |  |
| 5 | 136.74 | 4.657 | 1.43875 / 94.9 |  |
| 6 | -61.857 | 0.1 | air |  |
| 7 | 42.641 | 7.5 | 1.497 / 81.5 |  |
| 8 | -26.561 | 1.2 | 1.8 / 29.8 |  |
| 9 | 16.317 | 8 | 1.497 / 81.5 |  |
| 10 | -112.659 | 0.1 | air |  |
| 11 | 20.906 | 3.4 | 1.48749 / 70.2 |  |
| 12 | 69.731 | 15 | air |  |
| 13 | infinity | 4.179 | air | stop |
| 14 | 31.133 | 3 | 1.6968 / 55.5 | asphere |
| 15 | 83.429 | 8.069 | air | asphere |
| 16 | -14.78 | 1.5 | 1.72825 / 28.5 |  |
| 17 | 377.281 | 14.442 | air |  |
| 18 | -58.42 | 7.5 | 1.834 / 37.3 |  |
| 19 | -30.367 | 0.1 | air |  |
| 20 | 142.253 | 7.5 | 1.883 / 40.8 |  |
| 21 | -104.736 | 25 | air |  |
| 22 | infinity | 66 | air |  |
| 23 | infinity | 26 | air |  |
| 24 | -123.931 | 5 | 1.84666 / 23.8 |  |
| 25 | -66.416 | d25 | air |  |
| 26 | 16.158 | 5 | 1.50941 / 55.9 | asphere |
| 27 | 29.789 | 6 | air | asphere |
| 28 | 95.399 | 5.551 | 1.497 / 81.5 |  |
| 29 | -606.104 | 0.1 | air |  |
| 30 | 29.587 | 14 | 1.497 / 81.5 |  |
| 31 | -313.33 | 0.1 | air |  |
| 32 | 17.316 | 11.5 | 1.618 / 63.3 |  |
| 33 | -79.552 | 1.2 | 1.84666 / 23.8 |  |
| 34 | 23.158 | d34 | air |  |
| 35 | 82.794 | 3.798 | 1.65412 / 39.7 |  |
| 36 | 165.981 | 6.555 | air |  |
| 37 | -11.715 | 2 | 1.72 / 50.2 |  |
| 38 | -23.25 | d38 | air |  |
| 39 | -25.679 | 2.771 | 1.50941 / 55.9 | asphere |
| 40 | 88.427 | d40 | air | asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | -0.27032 | 0 | -1.7122E-06 | 0 | -4.8307E-08 | 0 | -7.1105E-11 | 0 |
| 15 | 29.96503 | 0 | -8.6712E-06 | 0 | -1.3308E-07 | 0 | 8.4508E-11 | -2.4377E-12 |
| 26 | -0.95615 | 0 | -3.9178E-05 | 0 | 7.6436E-09 | 0 | 1.152E-11 | 0 |
| 27 | 0 | 0 | -2.1634E-05 | 0 | -3.2354E-09 | 0 | 1.1096E-11 | 0 |
| 39 | -7.25487 | -6.9132E-04 | 2.5862E-05 | -1.0797E-06 | 1.5706E-09 | 5.0312E-10 | -1.0505E-12 | 0 |
| 40 | 0 | -3.4974E-04 | -2.1343E-06 | 1.4598E-07 | -2.0408E-09 | 2.6928E-11 | -6.6259E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) | position 1 | 3.96 | mm | 0.0158 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- Two flat mirrors fold the light between the lenses and the curved mirror. They are left out here:
  the path is drawn straight, with the same distances, and the signs behind each mirror are turned.
- The table of the odd aspheric terms names surfaces 40 and 41. The lens table marks 41 and 42 as
  such surfaces (**), and only there is the picture sharp.
- The table prints a half angle of view of 71.2 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.7 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
