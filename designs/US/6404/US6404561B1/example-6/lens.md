# Zoom lens, 11 elements, 5.3 to 50.1 mm, f/2.68 to 3.6

- lens: US6404561B1/example-6
- source: US6404561B1
- example: Example 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 50.1
- f_number: 2.68 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 11 elements and 4
aspheric surfaces. The focal length is 5.3 to 50.1 mm at f/2.68 to 3.6. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 2.68 | 0.7 | 26.404 | 7.03 | 1.341 | 8.213529 |
| 2 | 12.6 | 2.99 | 13.461 | 13.643 | 4.412 | 3.96 | 8.211738 |
| 3 | 50.1 | 3.6 | 26.604 | 0.5 | 0.8 | 7.572 | 8.16975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.184 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 31.633 | 4.921 | 1.4931 / 83.58 | element 2 |
| 3 | 737.681 | 0.1 | air |  |
| 4 | 29.287 | 3.401 | 1.7545 / 51.57 | element 3 |
| 5 | 76.097 | d5 | air |  |
| 6 | 67.989 | 0.9 | 1.7545 / 51.57 | element 4 |
| 7 | 6.835 | 4.527 | air | asphere |
| 8 | -63.145 | 0.8 | 1.63854 / 55.62 | element 5 |
| 9 | 12.522 | 2.492 | 1.84666 / 23.82 | element 6 |
| 10 | 70.342 | d10 | air | asphere |
| 11 | infinity | 1 | air | stop |
| 12 | 32.48 | 2.226 | 1.58267 / 46.43 | element 7 |
| 13 | -14.911 | 0.8 | 1.84666 / 23.82 | element 8 |
| 14 | -40.873 | d14 | air |  |
| 15 | 7.288 | 6.052 | 1.58267 / 46.46 | element 9 |
| 16 | -14.17 | 0.108 | air |  |
| 17 | -19.169 | 1.201 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 24.411 | d18 | air | asphere |
| 19 | infinity | 3 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -3.092E-06 | -1.5275E-06 | 1.3017E-07 | -3.6324E-09 |
| 10 | 0 | -9.2062E-05 | -1.0571E-06 | 4.0713E-08 | -8.7049E-10 |
| 17 | 0 | 3.0299E-04 | -1.3575E-05 | -5.1291E-07 | 1.6304E-08 |
| 18 | 0 | 1.0542E-03 | 1.027E-05 | -1.1812E-06 | 5.9254E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 12.6 | mm | 0.0504 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 50.1 | mm | 0.2 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 5.2618). The
  printed focal lengths are rounded or belong to slightly other spaces.
- A4 of surface 10 is printed as -0.92062 x 19^-4 and was read as x 10^-4.
- The table was read by an AI from the text of the patent and traced before it was taken.
