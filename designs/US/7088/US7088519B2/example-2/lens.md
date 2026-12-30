# Zoom lens, 7 elements, 5.14 to 15.71 mm, f/2.8 to 5.2

- lens: US7088519B2/example-2
- source: US7088519B2
- example: Example 2, table 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.14 to 15.71
- f_number: 2.8 to 5.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.14 to 15.71 mm at f/2.8 to 5.2. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.52.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 13.84 | 4.1 | 0.84 | 0.4115972 |
| 2 | 14.54 | 4.98 | 2.57 | 15.5 | 0.84 | 0.4192667 |
| 3 | 5.56 | 2.9 | 12.55 | 4.62 | 0.83 | 0.4123989 |
| 4 | 15.71 | 5.2 | 2.11 | 16.93 | 0.87 | 0.3859052 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.1456 | 1.3 | 1.8061 / 40.71 | element 1 |
| 2 | 4.4868 | 1.3 | air | asphere |
| 3 | 7.3521 | 2.2 | 1.84666 / 23.78 | element 2 |
| 4 | 21.5379 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 8.0088 | 1.5 | 1.58313 / 59.44 | element 3 |
| 7 | -22.6102 | 0.2 | air | asphere |
| 8 | 5.2078 | 1.6 | 1.744 / 44.79 | element 4 |
| 9 | 18.647 | 0.8 | 1.84666 / 23.78 | element 5 |
| 10 | 3.6276 | 0.8 | air |  |
| 11 | -17.54 | 1 | 1.834 / 37.17 | element 6 |
| 12 | -13.4024 | d12 | air |  |
| 13 | 14.6125 | 2.2 | 1.755 / 52.32 | element 7 |
| 14 | -37.0829 | d14 | air |  |
| 15 | infinity | 2.26 | 1.54437 / 70.51 | plate |
| 16 | infinity | 0.71 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8403 | 3.6335E-04 | 3.9894E-06 | 2.2275E-08 | -2.4942E-09 |
| 7 | -22.1166 | 1.3291E-04 | 6.9879E-06 | 8.9201E-08 | 3.6495E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | Example 2, table 2 in text.md |
| f_2 | focal length | position 2 | 14.54 | mm | 0.0582 | printed | Example 2, table 2 in text.md |
| f_3 | focal length | position 3 | 5.56 | mm | 0.0222 | printed | Example 2, table 2 in text.md |
| f_4 | focal length | position 4 | 15.71 | mm | 0.0628 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses parts of the image of different size. The image height is 3.00 mm for positions 1
  and 2, 3.52 mm for 3 and 4.
- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The same lens is used with image sensors of different size. For each size the patent gives a zoom
  range of its own (wide-angle and telephoto end).
- The back focus is printed as 0.80; the table gives 0.41 at all positions. It is not taken as an
  expected value.
- The table was read by an AI from the text of the patent and traced before it was taken.
