# Zoom lens, 12 elements, 1 to 9.75 mm, f/1.85 to 2.43

- lens: US6473231B2/example-4
- source: US6473231B2
- example: Numerical example 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.75
- f_number: 1.85 to 2.43
- half_field_deg: 30.25 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 12 elements and 3 aspheric surfaces. The focal length is 1 to
9.75 mm at f/1.85 to 2.43, with a half field of 30.25 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.25 | 0.14 | 2.77 | 1.69 | 0.5417125 |
| 2 | 4.42 | not given | not given | 2.15 | 0.76 | 1.09 | 1.137846 |
| 3 | 9.75 | 2.43 | 3.4 | 2.72 | 0.19 | 1.94 | 0.3135726 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.432 | 0.18 | 1.84666 / 23.8 | element 1 |
| 2 | 4.279 | 1.21 | 1.71299 / 53.8 | element 2 |
| 3 | -16.292 | 0.04 | air |  |
| 4 | 3.174 | 0.6 | 1.77249 / 49.6 | element 3 |
| 5 | 6.374 | d5 | air |  |
| 6 | 4.59 | 0.14 | 1.88299 / 40.8 | element 4 |
| 7 | 1.088 | 0.56 | air |  |
| 8 | -1.302 | 0.12 | 1.717 / 47.9 | element 5 |
| 9 | 1.618 | 0.44 | 1.84666 / 23.8 | element 6 |
| 10 | -7.312 | d10 | air |  |
| 11 | infinity | 0.31 | air | stop |
| 12 | 1.614 | 0.45 | 1.58312 / 59.4 | element 7, asphere |
| 13 | 23.575 | 0.02 | air |  |
| 14 | 2.006 | 0.14 | 1.84666 / 23.8 | element 8 |
| 15 | 1.372 | 0.43 | air |  |
| 16 | 5.106 | 0.26 | 1.58312 / 59.4 | element 9, asphere |
| 17 | -21.356 | d17 | air |  |
| 18 | 2.762 | 0.64 | 1.58312 / 59.4 | element 10, asphere |
| 19 | -1.484 | 0.12 | 1.84666 / 23.8 | element 11 |
| 20 | -2.909 | 0.71 | air |  |
| 21 | infinity | 0.88 | 1.51633 / 64.1 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.01847 | -2.316E-02 | 1.045E-03 | -4.875E-03 | 0 |
| 16 | 9.862 | -1.198E-02 | -1.155E-03 | -2.915E-03 | 5.173E-03 |
| 18 | -1.754 | 6.556E-03 | -5.764E-03 | 1.252E-02 | -3.69E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.14 | printed | Numerical example 4 in text.md |
| f_2 | focal length | position 2 | 4.42 | mm | 0.14 | printed | Numerical example 4 in text.md |
| f_3 | focal length | position 3 | 9.75 | mm | 0.14 | printed | Numerical example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints "B = 5.173e-0" for A10 of surface 16. It is 5.173e-03: with it the light is
  sharp over the whole field at all three positions.
- The space behind surface 17 and the distance of the image always add up to the same length: the
  last lens moves to focus, the image stays in place.
- The focal lengths of the table are 0.3 to 1.3 percent shorter than printed.
- All lengths are given for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
