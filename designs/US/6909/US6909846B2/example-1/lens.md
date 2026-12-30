# Zoom lens with a diffractive face, digital camera, 2.38-6.71 mm, example 1

- lens: US6909846B2/example-1
- source: US6909846B2
- example: Example 1, table 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.38 to 6.71
- f_number: 2.97 to 5.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens systems". It has 6 elements and 3
aspheric surfaces. The focal length is 2.38 to 6.71 mm at f/2.97 to 5.38. The table gives 2
positions.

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

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 2.38 | 2.97 | 5.14929 | 2.44306 | 0.72975 |
| 2 | 6.71 | 5.38 | 0.5365 | 7.37249 | 0.72975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 278.4089 | 0.4 | 1.83481 / 42.72 | element 1, asphere |
| 2 | 2.18598 | 0.8 | air |  |
| 3 | 3.03431 | 0.8 | 1.80518 / 25.43 | element 2 |
| 4 | 7.1981 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.03744 | 0.8 | 1.7725 / 49.61 | element 3, asphere |
| 7 | -12.63804 | 0.05 | air | diffractive |
| 8 | 3.49472 | 0.8 | 1.72047 / 34.72 | element 4 |
| 9 | 1.6437 | d9 | air |  |
| 10 | 10.36775 | 0.8 | 1.58313 / 59.62 | element 5, asphere |
| 11 | -5.41266 | 0.2 | air |  |
| 12 | infinity | 1.2 | 1.54437 / 70.51 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.208E-03 | 1.4887E-04 | -1.1873E-04 | 1.8007E-05 |
| 6 | -1.9643 | -4.8059E-03 | 7.9972E-03 | -7.3921E-03 | 2.2593E-03 |
| 10 | 15.8196 | -7.18E-03 | 1.06E-03 | -1.7395E-04 | -1.2324E-05 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 7 | -1.0149E-02 | -1.0505E-03 | -1.5937E-03 | -1.9937E-04 | 1.4122E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.38 | mm | 0.00952 | printed | Example 1, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.72975 | mm | 0.02 | printed | Example 1, table 2 in text.md |
| f_2 | focal length | position 2 | 6.71 | mm | 0.0268 | printed | Example 1, table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.72975 | mm | 0.02 | printed | Example 1, table 2 in text.md |
| f1 | focal length of the first group | surfaces 1 to 4 | -5.5436 | mm | 0.005 | printed | table 2 in text.md |
| f2 | focal length of the second group | surfaces 6 to 9, with the diffractive face | 4.39149 | mm | 0.005 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives the diffractive face as a very thin layer of index 10001 (surfaces 7 and 8 of the
  patent, "ultra-high index method"). Here it is one surface (7) with the optical path that this
  layer adds: 10000 times the printed terms. The surfaces behind it have a number that is one lower
  than in the patent.
- kappa in the patent is 1 + K; K here is kappa - 1.
- The Abbe numbers were calculated from the printed indices at the F, d and C lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
