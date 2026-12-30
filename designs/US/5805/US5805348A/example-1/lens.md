# Printer lens, 5 elements, 118.5 to 132.4 mm, f/9.73, for prints about 2 times larger, f/9.73

- lens: US5805348A/example-1
- source: US5805348A
- example: Table 1 in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 118.54 to 132.43
- f_number: 9.73
- half_field_deg: 16
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Eastman Kodak Company from the patent "Lens system with reduced sensitivities and
a method of manufacturing". It has 5 elements with spherical surfaces only. The focal length is
118.54 to 132.43 mm at f/9.73, with a half field of 16 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed with three decimals and are for the middle wavelength of the patent, 546.1
  nm. Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image. The printed distance is an
  expected result.

| position | focal length | magnification | object distance | d6 | d10 | image height | stop diameter |
|---|---|---|---|---|---|---|---|
| 1 | 125.5 | -0.4817 | 388.68 | 0.649 | 172.7838 | 53.5 | 12.26 |
| 2 | 118.54 | -0.41408 | 409 | 1.3 | 152.3888 | 46.1 | 11.62 |
| 3 | 123.23 | -0.45683 | 396.21 | 0.853 | 165.6679 | 50.8 | 12.05 |
| 4 | 127.22 | -0.50302 | 382.37 | 0.5 | 178.5403 | 55.9 | 12.42 |
| 5 | 132.43 | -0.57471 | 363.99 | 0.07 | 197.4039 | 63.7 | 12.89 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.9072 | 3 | 1.691 / 54.7 | element 1 |
| 2 | -35.9072 | 2 | 1.847 / 23.8 | element 2 |
| 3 | -43.7234 | 0.306 | air |  |
| 4 | infinity | 0.8 | air |  |
| 5 | -29.5881 | 2.501 | 1.713 / 53.8 | element 3 |
| 6 | -33.8587 | d6 | air |  |
| 7 | -32.915 | 1.729 | 1.532 / 48.8 | element 4 |
| 8 | 32.915 | 2 | air |  |
| 9 | -22.8657 | 2.5 | 1.713 / 53.8 | element 5 |
| 10 | -19.6416 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 125.5 | mm | 0.5 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 118.54 | mm | 0.5 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 123.23 | mm | 0.5 | printed | Table 1 in text.md |
| f_4 | focal length | position 4 | 127.22 | mm | 0.5 | printed | Table 1 in text.md |
| f_5 | focal length | position 5 | 132.43 | mm | 0.5 | printed | Table 1 in text.md |
| image_distance_1 | distance from the last surface to the image | position 1 | 172.01 | mm | 1 | printed | Table 1D in text.md |
| image_distance_2 | distance from the last surface to the image | position 2 | 151.66 | mm | 1 | printed | Table 1D in text.md |
| image_distance_3 | distance from the last surface to the image | position 3 | 164.91 | mm | 1 | printed | Table 1D in text.md |
| image_distance_4 | distance from the last surface to the image | position 4 | 177.75 | mm | 1 | printed | Table 1D in text.md |
| image_distance_5 | distance from the last surface to the image | position 5 | 196.56 | mm | 1 | printed | Table 1D in text.md |
| magnification_1 | magnification | position 1 | -0.4817 |  | 0.004 | printed | Table 1D in text.md |
| magnification_2 | magnification | position 2 | -0.41408 |  | 0.004 | printed | Table 1D in text.md |
| magnification_3 | magnification | position 3 | -0.45683 |  | 0.004 | printed | Table 1D in text.md |
| magnification_4 | magnification | position 4 | -0.50302 |  | 0.004 | printed | Table 1D in text.md |
| magnification_5 | magnification | position 5 | -0.57471 |  | 0.004 | printed | Table 1D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a half field of 16 degrees; the table gives the image heights and the stop
  diameters of table 1B.
- One space (d6, "A" in the patent) sets the focal length and the magnification; object and image
  keep their total distance. The first position is the nominal one.
- The indices have three decimals only, so the lengths are 0.3 % longer than printed.
- The surface numbers behind the stop are one higher than in the patent, because the stop is surface
  4 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
