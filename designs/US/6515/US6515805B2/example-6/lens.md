# Zoom lens, 5 elements, 1.8 to 5.2 mm, f/2.2 to 4.1

- lens: US6515805B2/example-6
- source: US6515805B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.8 to 5.2
- f_number: 2.2 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 5 elements and 5
aspheric surfaces. The focal length is 1.8 to 5.2 mm at f/2.2 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 1.8 | 2.2 | 4.826 | 0.4 | 0.3302374 |
| 2 | 3.6 | 3.21 | 1.821 | 2.454 | 0.3310465 |
| 3 | 5.2 | 4.1 | 0.911 | 4.296 | 0.3012849 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.542 | 0.9 | 1.522 / 52.2 | element 1, asphere |
| 2 | 2.8 | d2 | air | asphere |
| 3 | infinity | 0.3 | air | stop |
| 4 | 2.391 | 1.8 | 1.80518 / 25.43 | element 2, asphere |
| 5 | 2.567 | 0.1 | air |  |
| 6 | 2.57 | 1.124 | 1.522 / 52.2 | element 3 |
| 7 | -10.043 | d7 | air | asphere |
| 8 | 3.001 | 1 | 1.58913 / 61.25 | element 4 |
| 9 | 4.9 | 0.836 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 | element 5 |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.9845E-03 | 1.8758E-04 | -7.9325E-05 | 3.7777E-06 |
| 2 | 0 | -7.0403E-03 | 1.3718E-02 | -3.135E-03 | 2.983E-04 |
| 4 | 0 | -1.1093E-02 | 9.298E-03 | -5.3782E-03 | 9.2193E-04 |
| 7 | 0 | 4.1827E-03 | 8.2585E-02 | -1.5599E-01 | 1.1075E-01 |
| 9 | 0 | 3.8672E-02 | -1.2082E-02 | -4.3639E-03 | 1.8801E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.8 | mm | 0.0072 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 3.6 | mm | 0.0144 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 5.2 | mm | 0.0208 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- d5 is printed as 1.100 and was read as 0.100: only then do all focal lengths follow and the image
  stays in place.
- The image stays at the same place at all positions, which shows that the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
