# Zoom lens, 6 elements, 5.97 to 16.88 mm, f/3 to 5.41

- lens: US7075734B2/example-2
- source: US7075734B2
- example: Example 2, table 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 3 to 5.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 5.97 to 16.88 mm at f/3 to 5.41. The table gives 2 positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 5.97 | 3 | 13.59112 | 5.62414 | 1.48448 |
| 2 | 16.88 | 5.41 | 1.99322 | 18.01814 | 1.48448 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 700 | 0.8 | 1.83481 / 42.72 | element 1, asphere |
| 2 | 6.05258 | 2 | air |  |
| 3 | 8.40507 | 2 | 1.80518 / 25.43 | element 2 |
| 4 | 18.20566 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 13.37863 | 2 | 1.7725 / 49.61 | element 3, asphere |
| 7 | -31.77566 | 0 | 10001 / -3.453 | diffractive layer |
| 8 | -31.77566 | 0.1 | air | asphere |
| 9 | 8.68131 | 2.55 | 1.834 / 37.17 | element 4 |
| 10 | -5.31656 | 0.9 | 1.69895 / 30.13 | element 5 |
| 11 | 4.13273 | d11 | air |  |
| 12 | 26.07609 | 2 | 1.58313 / 59.62 | element 6, asphere |
| 13 | -13.60898 | 0.6 | air |  |
| 14 | infinity | 2.3 | 1.54437 / 70.51 | plate |
| 15 | infinity | 0.325 | air |  |
| 16 | infinity | 0.6 | 1.51633 / 64.14 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.5789E-04 | -5.31E-06 | 1.5362E-07 | -1.2803E-09 |
| 6 | -1.9643 | 0 | -4.9459E-04 | 6.5182E-05 | -1.3725E-05 | 7.9412E-07 |
| 8 | 0 | -1.5091E-07 | -6.2264E-09 | 5.1676E-10 | 6.0532E-11 | -1.1024E-11 |
| 12 | 15.8196 | 0 | -4.5173E-04 | 1.5226E-05 | -6.4204E-07 | 5.4372E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Example 2, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.48448 | mm | 0.03 | printed | Example 2, table 3 in text.md |
| f_2 | focal length | position 2 | 16.88 | mm | 0.0675 | printed | Example 2, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.48448 | mm | 0.03 | printed | Example 2, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  at the d line (ultra-high index method), whose second face is an asphere with a tiny difference in
  shape.
- The Abbe numbers are calculated from the printed indices at the d, C and F lines.
- The space behind the stop (surface 5) is printed as 1.00000; 0.40000 is used: with it both focal
  lengths and the image distance fit exactly (5.974, 16.877, 1.484 and 1.484), as printed they are
  2.2 % and 1.4 % off. The printed focal lengths of the three groups fit in both cases.
- C6 of surface 8 is printed as -5.16760 x 10^-10; the positive sign is used: with it light on the
  axis comes together three times better at both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.
