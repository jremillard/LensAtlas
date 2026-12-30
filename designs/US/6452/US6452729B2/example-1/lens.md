# Zoom lens for a digital camera, 8 elements, 4.45 to 12.7 mm, f/2.58 to 2.87

- lens: US6452729B2/example-1
- source: US6452729B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.58 to 2.87
- half_field_deg: 38.4 to 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a digital camera. 8 elements, 5 aspheric surfaces. A negative front
group, then groups that move in front of a small image sensor with a cover plate.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.58 | 38.4 | 12.312 | 1.233 | 2.066 | 1.1987 |
| 2 | 7.8 | 2.79 | 22.95 | 5 | 5.941 | 1.344 | 1.197 |
| 3 | 12.7 | 2.87 | 14.25 | 1 | 11.857 | 0.7 | 1.1935 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.698 | 0.8 | 1.54072 / 47.22 | element 1 |
| 2 | 5.198 | 3.187 | air |  |
| 3 | -29.535 | 0.8 | 1.52200 / 52.20 | element 2, asphere |
| 4 | 8.903 | 1.149 | air | asphere |
| 5 | 13.334 | 1.5 | 1.84666 / 23.82 | element 3 |
| 6 | 97.326 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 9.366 | 1.705 | 1.75450 / 51.57 | element 4 |
| 9 | 40.867 | 0.1 | air |  |
| 10 | 6.624 | 2.251 | 1.75450 / 51.57 | element 5 |
| 11 | 39.738 | 0.448 | air |  |
| 12 | -1936.446 | 0.8 | 1.84666 / 23.82 | element 6 |
| 13 | 4.801 | 0.783 | air |  |
| 14 | 5.654 | 2.567 | 1.52200 / 52.20 | element 7 |
| 15 | 76.172 | d15 | air | asphere |
| 16 | -50 | 3 | 1.75450 / 51.57 | element 8, asphere |
| 17 | -10.441 | d17 | air | asphere |
| 18 | infinity | 2 | 1.51680 / 64.20 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.4512E-04 | -2.7859E-05 | 4.5026E-07 |
| 4 | 0 | 8.035E-05 | -3.5506E-05 | 3.3543E-07 |
| 15 | 0 | 1.5384E-03 | 3.312E-05 | 8.4739E-07 |
| 16 | 0 | -5.5664E-04 | -1.9026E-05 | 1.6174E-06 |
| 17 | 0 | 1.5165E-04 | -2.3729E-05 | 1.3818E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0508 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 50.000 for the radius of surface 16. The minus sign is lost: with -50 the three
  printed focal lengths follow and the image stays in one place; example 2 has -50.000 there too.
- Two aspheric terms are corrected: A6 of surface 16 is -0.19026E-4 (the patent prints it without
  the minus sign) and A4 of surface 17 is 0.15165E-3 (the patent prints 0.15165E-4). With both,
  oblique points are sharp and the edge of the picture lies at the same height of 3.35 mm at all
  three positions, as in all other examples; as printed it lies at 3.28, 3.19 and 3.11 mm and is
  blurred by up to 0.6 mm.
- The patent does not print the distance of the image. The last thickness is calculated: 1.199,
  1.197, 1.194 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
