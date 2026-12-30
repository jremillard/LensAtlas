# Zoom lens, 5 elements, 2.38 to 6.71 mm, f/2.97 to 5.38

- lens: US7075734B2/example-1
- source: US7075734B2
- example: Example 1, table 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.38 to 6.71
- f_number: 2.97 to 5.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 2.38 to 6.71 mm at f/2.97 to 5.38. The table gives 2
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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d10 | d14 |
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
| 7 | -12.63804 | 0 | 10001 / -3.453 | diffractive layer |
| 8 | -12.63804 | 0.05 | air | asphere |
| 9 | 3.49472 | 0.8 | 1.72047 / 34.72 | element 4 |
| 10 | 1.6437 | d10 | air |  |
| 11 | 10.36775 | 0.8 | 1.58313 / 59.62 | element 5, asphere |
| 12 | -5.41266 | 0.2 | air |  |
| 13 | infinity | 1.2 | 1.54437 / 70.51 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 4.208E-03 | 1.4887E-04 | -1.1873E-04 | 1.8007E-05 |
| 6 | -1.9643 | 0 | -4.8059E-03 | 7.9972E-03 | -7.3921E-03 | 2.2593E-03 |
| 8 | 0 | -1.0149E-06 | -1.0505E-07 | -1.5937E-07 | -1.9937E-08 | 1.4122E-07 |
| 11 | 15.8196 | 0 | -7.18E-03 | 1.06E-03 | -1.7395E-04 | -1.2324E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.38 | mm | 0.00952 | printed | Example 1, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.72975 | mm | 0.03 | printed | Example 1, table 2 in text.md |
| f_2 | focal length | position 2 | 6.71 | mm | 0.0268 | printed | Example 1, table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.72975 | mm | 0.03 | printed | Example 1, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  at the d line (ultra-high index method), whose second face is an asphere with a tiny difference in
  shape.
- The Abbe numbers are calculated from the printed indices at the d, C and F lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
