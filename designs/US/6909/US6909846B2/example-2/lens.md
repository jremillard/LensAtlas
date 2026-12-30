# Zoom lens with a diffractive face, digital camera, 5.97-16.88 mm, example 2

- lens: US6909846B2/example-2
- source: US6909846B2
- example: Example 2, table 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 3 to 5.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens systems". It has 8 elements and 3
aspheric surfaces. The focal length is 5.97 to 16.88 mm at f/3 to 5.41. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d10 | d16 |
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
| 7 | -31.77566 | 0.1 | air | diffractive |
| 8 | 8.68131 | 2.55 | 1.834 / 37.17 | element 4 |
| 9 | -5.31656 | 0.9 | 1.69895 / 30.13 | element 5 |
| 10 | 4.13273 | d10 | air |  |
| 11 | 26.07609 | 2 | 1.58313 / 59.62 | element 6, asphere |
| 12 | -13.60898 | 0.6 | air |  |
| 13 | infinity | 2.3 | 1.54437 / 70.51 | element 7 |
| 14 | infinity | 0.325 | air |  |
| 15 | infinity | 0.6 | 1.51633 / 64.14 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.5789E-04 | -5.31E-06 | -1.5362E-07 | -1.2803E-09 |
| 6 | -1.9643 | -4.94559E-04 | 6.5182E-05 | -1.3725E-05 | 7.9412E-07 |
| 11 | 15.8196 | -4.5173E-04 | 1.5226E-05 | -6.4204E-07 | 5.4372E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 7 | -1.5091E-03 | -6.2264E-05 | -5.1676E-06 | 6.0532E-07 | -1.1024E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Example 2, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.48448 | mm | 0.02 | printed | Example 2, table 3 in text.md |
| f_2 | focal length | position 2 | 16.88 | mm | 0.0675 | printed | Example 2, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.48448 | mm | 0.02 | printed | Example 2, table 3 in text.md |
| f1 | focal length of the first group | surfaces 1 to 4 | -13.9382 | mm | 0.005 | printed | table 3 in text.md |
| f2 | focal length of the second group | surfaces 6 to 10, with the diffractive face | 11.04147 | mm | 0.005 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the stop (surface 5) is printed as 1.00000 and was read as 0.4: only then do the
  focal lengths (5.974 and 16.88 mm) and the image distance follow at both positions. The shift that
  is needed is the same at both (0.600 and 0.601 mm).
- The table gives the diffractive face as a very thin layer of index 10001 (surfaces 7 and 8 of the
  patent, "ultra-high index method"). Here it is one surface (7) with the optical path that this
  layer adds: 10000 times the printed terms. The surfaces behind it have a number that is one lower
  than in the patent.
- kappa in the patent is 1 + K; K here is kappa - 1.
- The Abbe numbers were calculated from the printed indices at the F, d and C lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
