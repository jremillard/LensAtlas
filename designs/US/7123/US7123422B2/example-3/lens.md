# Zoom lens, 12 elements, 55 to 194 mm, f/3.72 to 5.65

- lens: US7123422B2/example-3
- source: US7123422B2
- example: Example 3, table 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 55 to 194
- f_number: 3.72 to 5.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 55 to 194 mm at f/3.72 to 5.65. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 55 | 3.72 | 1.5759 | 21.50538 | 38.50002 |
| 2 | 194 | 5.65 | 33.55799 | 1.66215 | 63.15804 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.02481 | 1.4 | 1.75692 | element 1 |
| 2 | 31.48045 | 7.51878 | 1.5168 | element 2 |
| 3 | -152.65341 | d3 | air |  |
| 4 | -88.08894 | 2.87459 | 1.84666 | element 3 |
| 5 | -24.67927 | 1.2 | 1.6968 | element 4 |
| 6 | 69.33417 | 2.22689 | air |  |
| 7 | -33.7756 | 1.2 | 1.772789 | element 5 |
| 8 | 467.93979 | d8 | air |  |
| 9 | 49.62686 | 4.30672 | 1.518601 | element 6 |
| 10 | -63.09478 | 0.8 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 70.71528 | 5.82118 | 1.603001 | element 7 |
| 13 | -23.46641 | 1.2 | 1.80384 | element 8 |
| 14 | 150 | 0 | 10001 | diffractive layer |
| 15 | 150 | 0.1 | air | asphere |
| 16 | 20.55443 | 4.36333 | 1.603001 | element 9 |
| 17 | 77.58508 | 11.78884 | air |  |
| 18 | 27.9154 | 1.2 | 1.804109 | element 10 |
| 19 | 11.5277 | 5.28546 | 1.60342 | element 11 |
| 20 | -34.4836 | 2.21402 | air |  |
| 21 | -16.26388 | 2 | 1.748099 | element 12 |
| 22 | 153.5842 | d22 | air | to the image |

Materials are given by their refractive index at the d line.

Refractive index at both printed lines (g is the g line):

| material | 0.5876 um | 0.4358 um |
|---|---|---|
| element 1 | 1.75692 | 1.78801 |
| element 2 | 1.5168 | 1.5267 |
| element 3 | 1.84666 | 1.89415 |
| element 4 | 1.6968 | 1.71232 |
| element 5 | 1.77279 | 1.79232 |
| element 6 | 1.5186 | 1.52767 |
| element 7 | 1.603 | 1.61437 |
| element 8 | 1.80384 | 1.83464 |
| diffractive layer | 10001 | 7418.69 |
| element 9 | 1.603 | 1.61437 |
| element 10 | 1.80411 | 1.82581 |
| element 11 | 1.60342 | 1.62381 |
| element 12 | 1.7481 | 1.76589 |

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 15 | 0 | -6.1491E-09 | -9.4702E-12 | 2.9961E-14 | -3.002E-15 | 1.1891E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55 | mm | 0.22 | printed | Example 3, table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.50002 | mm | 0.1 | printed | Example 3, table 4 in text.md |
| f_2 | focal length | position 2 | 194 | mm | 0.776 | printed | Example 3, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  at the d line (ultra-high index method), whose second face is an asphere with a tiny difference in
  shape.
- The patent prints the indices at the d and g lines and no Abbe numbers.
- The variable spaces are printed as d5 and d10; they are d3 and d8 of this table.
- C6 and C10 of surface 15 are printed as -2.99610 x 10^-14 and -1.18910 x 10^-17; the positive
  signs are used: example 2 prints the same digits with positive signs, and with them light on the
  axis comes together as in examples 1 and 2, with the printed ones it misses by more than 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
