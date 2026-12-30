# Compact zoom lens for 35 mm film, f = 26.06 to 49.18 mm

- lens: US5270861A/example-3
- source: US5270861A
- example: Example 3, Table 3
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.06 to 49.18
- f_number: 8.2 to 11.24
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small 35 mm camera with only four lenses, all spherical. The positive
front group carries the stop inside, the negative rear lens moves separately. Closer groups give the
longer focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), calculated from the glass code. The Abbe number is
  at the d line.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | A |
|---|---|---|---|
| 1 | 49.18 | 11.24 | 1.06 |
| 2 | 34.64 | 9.4 | 3.25 |
| 3 | 26.06 | 8.2 | 5.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.73 | 1.5 | 1.59127 / 61.3 | 589613 |
| 2 | 16.62 | 1.36 | air |  |
| 3 | infinity | 0.93 | air | stop |
| 4 | -68.99 | 1.73 | 1.55083 / 45.8 | 548458 |
| 5 | 19.86 | 1.14 | air |  |
| 6 | 31.71 | 7 | 1.77567 / 49.7 | 772497 |
| 7 | -12.07 | A | air |  |
| 8 | -9.91 | 2.48 | 1.57828 / 41.5 | 575415 |
| 9 | 1000 | 36.82544 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.18 | mm | 0.295 | printed | Table 3, EF |
| f_2 | focal length | position 2 | 34.64 | mm | 0.208 | printed | Table 3, EF |
| f_3 | focal length | position 3 | 26.06 | mm | 0.156 | printed | Table 3, EF |
| front_f | focal length of surfaces 1 to 7 |  | 15.1 | mm | 0.091 | printed | Table 3 |
| front_bf | back focus of the front group alone |  | 12.82 | mm | 0.12 | printed | Table 3 |
| rear_f | focal length of surfaces 8 to 9 |  | -16.95 | mm | 0.15 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the glasses as six-digit codes, for example 517642 for 1.517 and 64.2. The
  remarks have the codes. The focal lengths follow with the indexes of the e line, which are
  calculated here from the code. With the d line they are 0.3 to 0.5 percent longer.
- The front focus of the rear group is printed as -29.29; the table gives -16.96.
- Field: the text says that the lens is for a 35 mm camera. 21.6 mm is half the diagonal of its
  picture of 24 x 36 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
