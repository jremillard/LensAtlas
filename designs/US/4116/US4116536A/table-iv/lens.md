# Camera lens, 13 elements, 17.34 mm, f/2.8

- lens: US4116536A/table-iv
- source: US4116536A
- example: Table IV in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.34
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle lens". It has 13 elements with
spherical surfaces only. The focal length is 17.34 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.4 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.666 | 2.5 | 1.804 / 46.5 | element 1 |
| 2 | 19.851 | 6.18 | air |  |
| 3 | 40.109 | 2.5 | 1.804 / 46.5 | element 2 |
| 4 | 21.32 | 6.14 | air |  |
| 5 | 40.941 | 5.53 | 1.834 / 37.3 | element 3 |
| 6 | -114.274 | 0.1 | air |  |
| 7 | 28.479 | 1.5 | 1.62 / 60.3 | element 4 |
| 8 | 11.576 | 3.46 | air |  |
| 9 | 124.245 | 1.2 | 1.804 / 46.5 | element 5 |
| 10 | 15.67 | 12.61 | 1.487 / 70.4 | element 6 |
| 11 | -14.946 | 1.12 | air |  |
| 12 | -23.332 | 1.2 | 1.64 / 60.2 | element 7 |
| 13 | 11.206 | 4.27 | 1.62 / 36.3 | element 8 |
| 14 | -74.899 | 1.86 | air |  |
| 15 | 24.76 | 7.978 | 1.613 / 37 | element 9 |
| 16 | -51.619 | 6.797 | 1.805 / 25.5 | element 10 |
| 17 | 45.297 | 1.755 | air |  |
| 18 | -69.165 | 1.2 | 1.805 / 25.5 | element 11 |
| 19 | 27.831 | 4.9 | 1.569 / 63.1 | element 12 |
| 20 | -19.614 | 0.1 | air |  |
| 21 | 125.497 | 3.29 | 1.804 / 46.5 | element 13 |
| 22 | -42.886 | 39.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.34 | mm | 0.0694 | printed | Table IV in text.md |
| bf | paraxial focus from the last surface |  | 39.62 | mm | 0.10404 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glasses are printed only in Table I and hold for all six tables.
- For close focus (object at 183.1 mm) the space between L10 and L11 (surface 17) is 0.955.
- The image frame is 24 x 36 mm.
- Radius R22 is printed as -45.886. Used: -42.886. With it the focal length is 17.350 and the image
  distance 39.632 (printed 17.34 and 39.62), as printed they are 18.24 and 41.66; the focal length
  of lens L13 agrees too.
- The table was read by an AI from the text of the patent and traced before it was taken.
