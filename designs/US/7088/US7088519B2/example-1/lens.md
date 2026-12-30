# Zoom lens, 7 elements, 5.04 to 16.71 mm, f/2.806 to 5.236

- lens: US7088519B2/example-1
- source: US7088519B2
- example: Example 1, table 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 5.04 to 16.71
- f_number: 2.806 to 5.236
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.04 to 16.71 mm at f/2.806 to 5.236. The table gives 6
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
- Field: image heights up to 3.75.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.04 | 2.806 | 17.17 | 4.75 | 0.96 | 0.8 |
| 2 | 14.25 | 4.675 | 3.06 | 14.45 | 1.77 | 0.8 |
| 3 | 5.57 | 2.898 | 14.98 | 5.15 | 1.09 | 0.8 |
| 4 | 15.71 | 4.998 | 2.53 | 16.27 | 1.58 | 0.8 |
| 5 | 5.91 | 2.958 | 13.77 | 5.43 | 1.17 | 0.8 |
| 6 | 16.71 | 5.236 | 2.24 | 17.49 | 1.39 | 0.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.1976 | 1.4 | 1.8061 / 40.71 | element 1 |
| 2 | 4.7668 | 1.45 | air | asphere |
| 3 | 7.9031 | 2.2 | 1.84666 / 23.78 | element 2 |
| 4 | 23.363 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 8.0388 | 1.5 | 1.58313 / 59.44 | element 3 |
| 7 | -29.611 | 0.2 | air | asphere |
| 8 | 5.7475 | 1.8 | 1.744 / 44.79 | element 4 |
| 9 | 23.4773 | 0.8 | 1.84666 / 23.78 | element 5 |
| 10 | 3.9181 | 0.8 | air |  |
| 11 | -25.1787 | 1.1 | 1.834 / 37.17 | element 6 |
| 12 | -14.5297 | d12 | air |  |
| 13 | 19.9439 | 1.9 | 1.755 / 52.32 | element 7 |
| 14 | -33.2754 | d14 | air |  |
| 15 | infinity | 1.65 | 1.54437 / 70.51 | plate |
| 16 | infinity | 0.49 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.025 | 1.6193E-03 | -1.7072E-05 | 2.7036E-07 | -2.1682E-09 |
| 7 | -87.4358 | -9.317E-05 | 3.5007E-05 | -3.9125E-06 | 2.7023E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | Example 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.8 | mm | 0.03 | printed | Example 1, table 1 in text.md |
| f_2 | focal length | position 2 | 14.25 | mm | 0.057 | printed | Example 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.8 | mm | 0.03 | printed | Example 1, table 1 in text.md |
| f_3 | focal length | position 3 | 5.57 | mm | 0.0223 | printed | Example 1, table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.8 | mm | 0.03 | printed | Example 1, table 1 in text.md |
| f_4 | focal length | position 4 | 15.71 | mm | 0.0628 | printed | Example 1, table 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 0.8 | mm | 0.03 | printed | Example 1, table 1 in text.md |
| f_5 | focal length | position 5 | 5.91 | mm | 0.0236 | printed | Example 1, table 1 in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 0.8 | mm | 0.03 | printed | Example 1, table 1 in text.md |
| f_6 | focal length | position 6 | 16.71 | mm | 0.0668 | printed | Example 1, table 1 in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 0.8 | mm | 0.03 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses parts of the image of different size. The image height is 3.00 mm for positions 1
  and 2, 3.52 mm for 3 and 4, 3.75 mm for 5 and 6.
- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The same lens is used with image sensors of different size. For each size the patent gives a zoom
  range of its own (wide-angle and telephoto end).
- The space behind the stop (surface 5) is printed as 0.1000; 0.2000 is used: with it all six focal
  lengths fit within 0.2 %, as printed they are 0.5 % off, and the image distance fits the printed
  0.80 within 0.02.
- C4 of surface 7 is printed as -9.31700 x 10^-3; the power 10^-5 is used: with it light on the axis
  comes together, with the printed one it misses by many millimeters.
- The Abbe number of surface 3 is printed as 3.78; the same glass has 23.78 at surface 9.
- The table was read by an AI from the text of the patent and traced before it was taken.
