# Wide-angle lens, 10 elements, 1.725 mm, f/2

- lens: US10203487B2/example-4
- source: US10203487B2
- example: Example 4, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.725
- f_number: 2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Seiko Epson from the patent "Imaging lens system, imaging apparatus and
projector". It has 10 elements with spherical surfaces only. The focal length is 1.725 mm at f/2,
with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.697 | 1 | 1.91082 / 35.25 |  |
| 2 | 8.491 | 2.942 | air |  |
| 3 | 15.687 | 1 | 1.91082 / 35.25 |  |
| 4 | 6.074 | 3.027 | air |  |
| 5 | 155.505 | 1 | 1.8061 / 40.93 |  |
| 6 | 8 | 2.057 | air |  |
| 7 | -19.852 | 1 | 1.497 / 81.54 |  |
| 8 | 12.824 | 3 | 1.80809 / 22.76 |  |
| 9 | -10.935 | 5.128 | air |  |
| 10 | 7.303 | 1.481 | 1.6516 / 58.55 |  |
| 11 | -11.041 | 0.5 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | -5.348 | 1.884 | 1.84666 / 23.78 |  |
| 14 | 4.363 | 3 | 1.6228 / 57.05 |  |
| 15 | -5.063 | 0.1 | air |  |
| 16 | 14.44 | 1.446 | 1.62041 / 60.29 |  |
| 17 | -30.898 | 0.1 | air |  |
| 18 | 6.39 | 1.488 | 1.618 / 63.33 |  |
| 19 | 13.496 | 0.547 | air |  |
| 20 | infinity | 1.8 | 1.51633 / 64.14 | plane plate |
| 21 | infinity | 2 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.725 | mm | 0.0069 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
