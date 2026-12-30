# Zoom lens, 13 elements, 56.91 to 194 mm, f/3.73 to 5.64

- lens: US7123422B2/example-2
- source: US7123422B2
- example: Example 2, table 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 56.91 to 194
- f_number: 3.73 to 5.64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 56.91 to 194 mm at f/3.73 to 5.64. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d24 |
|---|---|---|---|---|---|
| 1 | 56.91 | 3.73 | 1.47621 | 20.99175 | 38.50002 |
| 2 | 194 | 5.64 | 33.3356 | 0.71119 | 60.00421 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.74734 | 1.4 | 1.75692 | element 1 |
| 2 | 32.60723 | 7.51878 | 1.5168 | element 2 |
| 3 | -151.34076 | 0.1 | air |  |
| 4 | 84.5 | 2 | 1.5168 | element 3 |
| 5 | 88 | d5 | air |  |
| 6 | -88.81223 | 2.87459 | 1.84666 | element 4 |
| 7 | -25.54935 | 1.2 | 1.6968 | element 5 |
| 8 | 60.2004 | 2.22689 | air |  |
| 9 | -33.85493 | 1.2 | 1.748099 | element 6 |
| 10 | 3205.27995 | d10 | air |  |
| 11 | 49.62686 | 4.30672 | 1.518601 | element 7 |
| 12 | -74.99845 | 0.8 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 65.01156 | 5.82118 | 1.603001 | element 8 |
| 15 | -23.76273 | 1.2 | 1.80384 | element 9 |
| 16 | 149.99989 | 0 | 10001 | diffractive layer |
| 17 | 150.00016 | 0.1 | air | asphere |
| 18 | 20.58525 | 4.55222 | 1.603001 | element 10 |
| 19 | 81.42333 | 12.09084 | air |  |
| 20 | 27.75124 | 0.90446 | 1.804109 | element 11 |
| 21 | 11.81096 | 5.58386 | 1.60342 | element 12 |
| 22 | -37.34213 | 2.32884 | air |  |
| 23 | -15.85966 | 1.22709 | 1.748099 | element 13 |
| 24 | 235.22793 | d24 | air | to the image |

Materials are given by their refractive index at the d line.

Refractive index at both printed lines (g is the g line):

| material | 0.5876 um | 0.4358 um |
|---|---|---|
| element 1 | 1.75692 | 1.78801 |
| element 2 | 1.5168 | 1.5267 |
| element 3 | 1.5168 | 1.5267 |
| element 4 | 1.84666 | 1.89415 |
| element 5 | 1.6968 | 1.71232 |
| element 6 | 1.7481 | 1.76589 |
| element 7 | 1.5186 | 1.52767 |
| element 8 | 1.603 | 1.61437 |
| element 9 | 1.80384 | 1.83464 |
| diffractive layer | 10001 | 7418.69 |
| element 10 | 1.603 | 1.61437 |
| element 11 | 1.80411 | 1.82581 |
| element 12 | 1.60342 | 1.62381 |
| element 13 | 1.7481 | 1.76589 |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -9.4702E-12 | 2.9961E-14 | -3.002E-15 | 1.1891E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.91 | mm | 0.228 | printed | Example 2, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.50002 | mm | 0.1 | printed | Example 2, table 3 in text.md |
| f_2 | focal length | position 2 | 194 | mm | 0.776 | printed | Example 2, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  at the d line (ultra-high index method), whose second face is an asphere with a tiny difference in
  shape.
- The patent prints the indices at the d and g lines and no Abbe numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
