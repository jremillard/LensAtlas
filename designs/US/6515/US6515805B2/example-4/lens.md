# Zoom lens, 4 elements, 2.3 to 5.6 mm, f/2.95 to 4.1

- lens: US6515805B2/example-4
- source: US6515805B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.3 to 5.6
- f_number: 2.95 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 4 elements and 5
aspheric surfaces. The focal length is 2.3 to 5.6 mm at f/2.95 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 2.3 | 2.95 | 10.247 | 0.7 | 1.493436 |
| 2 | 4.2 | 3.62 | 3.184 | 1.765 | 1.508869 |
| 3 | 5.6 | 4.1 | 1 | 2.596 | 1.471533 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.363 | 1.2 | 1.522 / 52.2 | element 1, asphere |
| 2 | 3.48 | d2 | air | asphere |
| 3 | 3.586 | 4 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 2.8 | 0.113 | air |  |
| 5 | 3.426 | 1.3 | 1.522 / 52.2 | element 3, asphere |
| 6 | -2.9 | 0.3 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | infinity | 1.64 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.7582E-04 | 3.2128E-04 | -2.5843E-05 | 5.9428E-07 |
| 2 | 0 | -2.2569E-03 | 5.4823E-04 | -7.9189E-05 | 0 |
| 3 | 0 | -1.9115E-03 | -3.7996E-04 | 2.6434E-05 | 0 |
| 5 | 0 | -3.8606E-02 | 5.9438E-02 | -5.8858E-02 | 0 |
| 6 | 0 | 1.7925E-03 | -9.6541E-03 | -7.1627E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.3 | mm | 0.0092 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 4.2 | mm | 0.0168 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 5.6 | mm | 0.0224 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 2.3364), `f_3`
  (calculated 5.5504). The printed focal lengths are rounded to two digits.
- A6 of surface 6 is printed as +0.0096541 and was read as negative: with that the rays over the
  full aperture and field meet about twice as well. Not sure.
- The image stays at the same place at all positions, which shows that the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
