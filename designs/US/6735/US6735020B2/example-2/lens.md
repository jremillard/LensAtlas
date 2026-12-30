# Zoom lens, 7 elements, 4 to 10 mm, f/2.8 to 4

- lens: US6735020B2/example-2
- source: US6735020B2
- example: Numeric Example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 10
- f_number: 2.8 to 4
- half_field_deg: 39.3 to 18.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 3 aspheric surfaces. The focal length is 4 to 10 mm at f/2.8 to 4, with a half field
of 39.3 to 18.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 2.8 | 39.3 | 13.14 | 2.21 | 3.36 | 3.62839 |
| 2 | 7.09 | not given | not given | 4.71 | 5.05 | 4.36 | 3.625156 |
| 3 | 10 | 4 | 18.1 | 1.55 | 8.03 | 5.21 | 3.620862 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.882 | 1 | 1.49171 / 57.4 | element 1 |
| 2 | 5.405 | 2.52 | air | asphere |
| 3 | 51.498 | 0.6 | 1.804 / 46.6 | element 2 |
| 4 | 7.206 | 1.04 | air |  |
| 5 | 9.932 | 2 | 1.84666 / 23.8 | element 3 |
| 6 | 46.317 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 4.712 | 1.8 | 1.49171 / 57.4 | element 4, asphere |
| 9 | -10.725 | 0.32 | air |  |
| 10 | -8.83 | 1.4 | 1.58306 / 30.2 | element 5 |
| 11 | 5.043 | 0.43 | air |  |
| 12 | 8.709 | 1.6 | 1.6968 / 55.5 | element 6 |
| 13 | -13.026 | d13 | air |  |
| 14 | 19.91 | 1.5 | 1.49171 / 57.4 | element 7, asphere |
| 15 | -302.095 | d15 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.79936E-02 | -5.61701E-04 | 1.61551E-05 | -2.24582E-06 | 7.63002E-08 | -2.1244E-09 |
| 8 | -0.109795 | 0 | -4.55203E-04 | -8.60311E-06 | 8.42391E-07 | -8.03342E-08 | 0 |
| 14 | 0 | 0 | -6.01215E-04 | 8.90015E-06 | 7.03373E-07 | -1.99661E-07 | 4.55392E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.016 | printed | Numeric Example 2 in text.md |
| f_2 | focal length | position 2 | 7.09 | mm | 0.0284 | printed | Numeric Example 2 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Numeric Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first aspheric coefficient (B) of surfaces 2 and 14 belongs to h²: only then do the printed
  focal lengths follow, and the image stays in place. C to G then belong to h⁴ to h¹². In example 1
  the first coefficient belongs to h⁴. At surface 8, whose row has fewer numbers, B is taken as h⁴
  as in example 1; then the focal lengths fit best.
- The table was read by an AI from the text of the patent and traced before it was taken.
