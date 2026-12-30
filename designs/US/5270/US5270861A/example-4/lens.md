# Compact zoom lens for 35 mm film, f = 25.99 to 49.85 mm

- lens: US5270861A/example-4
- source: US5270861A
- example: Example 4, Table 4
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.99 to 49.85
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
| 1 | 49.85 | 11.24 | 4.9 |
| 2 | 34.64 | 9.55 | 7.82 |
| 3 | 25.99 | 8.2 | 10.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.61 | 1.09 | 1.61547 / 58.6 | 613586 |
| 2 | -27.11 | 1 | air |  |
| 3 | infinity | 1.01 | air | stop |
| 4 | 17.08 | 2.14 | 1.81250 / 25.4 | 805254 |
| 5 | 7.54 | 8 | 1.65543 / 44.9 | 652449 |
| 6 | -13.14 | A | air |  |
| 7 | -10.25 | 1.5 | 1.51890 / 64.2 | 517642 |
| 8 | 298.46 | 35.04959 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.85 | mm | 0.299 | printed | Table 4, EF |
| f_2 | focal length | position 2 | 34.64 | mm | 0.208 | printed | Table 4, EF |
| f_3 | focal length | position 3 | 25.99 | mm | 0.156 | printed | Table 4, EF |
| front_f | focal length of surfaces 1 to 6 |  | 17.33 | mm | 0.104 | printed | Table 4 |
| front_bf | back focus of the front group alone |  | 17.38 | mm | 0.12 | printed | Table 4 |
| rear_f | focal length of surfaces 7 to 8 |  | -19.08 | mm | 0.15 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the glasses as six-digit codes, for example 517642 for 1.517 and 64.2. The
  remarks have the codes. The focal lengths follow with the indexes of the e line, which are
  calculated here from the code. With the d line they are 0.3 to 0.5 percent longer.
- Field: the text says that the lens is for a 35 mm camera. 21.6 mm is half the diagonal of its
  picture of 24 x 36 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
