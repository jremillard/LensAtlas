# Zoom lens, 16 elements, 17.55 to 53.4 mm, f/2.89

- lens: US7126759B2/example-3
- source: US7126759B2
- example: Example 3, table 3 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 53.4
- f_number: 2.89
- half_field_deg: 41.68 to 15.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 2
aspheric surfaces. The focal length is 17.55 to 53.4 mm at f/2.89, with a half field of 41.68 to
15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.68 | 39.3359 | 1.35 | 17.0734 | 38.44768 |
| 2 | 29.61 | 2.89 | 26.67 | 16.2369 | 10.8592 | 12.5106 | 41.41228 |
| 3 | 53.4 | 2.89 | 15.55 | 1.75 | 22.2313 | 5.5261 | 54.91327 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.749 | 2 | 1.79952 / 42.24 | element 1 |
| 2 | 22.5226 | 14.4873 | air |  |
| 3 | 74.2071 | 2 | 1.796681 / 45.37 | element 2 |
| 4 | 38.7933 | 8.0658 | air | asphere |
| 5 | -92.4063 | 1.3 | 1.56907 / 71.31 | element 3 |
| 6 | 58.4359 | 3.736 | 1.84666 / 23.78 | element 4 |
| 7 | 289.3259 | d7 | air |  |
| 8 | 180.6275 | 4.2583 | 1.6968 / 55.52 | element 5 |
| 9 | -50.6496 | 1 | 1.84666 / 23.78 | element 6 |
| 10 | -80.4575 | 0.1 | air |  |
| 11 | 41.9083 | 1 | 1.84666 / 23.78 | element 7 |
| 12 | 25.4611 | 6 | 1.48749 / 70.24 | element 8 |
| 13 | 157.3587 | 4.484 | air |  |
| 14 | 43.2622 | 5.7575 | 1.713 / 53.85 | element 9, asphere |
| 15 | -259.6633 | d15 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 128.9726 | 4.3615 | 1.84666 / 23.78 | element 10 |
| 18 | -24.3308 | 1 | 1.804 / 46.58 | element 11 |
| 19 | 49.4407 | 2.5995 | air |  |
| 20 | -31.3713 | 1 | 1.804 / 46.58 | element 12 |
| 21 | 115.9859 | d21 | air |  |
| 22 | 368.8076 | 5 | 1.49782 / 82.52 | element 13 |
| 23 | -28.1873 | 0.1 | air |  |
| 24 | 159.2657 | 2.7 | 1.618 / 63.38 | element 14 |
| 25 | -123.3241 | 0.1 | air |  |
| 26 | 65.0663 | 5.7301 | 1.49782 / 82.52 | element 15 |
| 27 | -28.1289 | 1 | 1.84666 / 23.78 | element 16 |
| 28 | -106.6177 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | -3.1938E-06 | -4.9432E-09 | 7.5106E-13 | -1.3241E-14 | -4.4693E-18 |
| 14 | 0 | 1E-08 | 3.7525E-10 | 1.0892E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 3, table 3 in text.md |
| f_2 | focal length | position 2 | 29.61 | mm | 0.118 | printed | Example 3, table 3 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The space behind surface 13 is printed as 1.0024, which seems to be its value at the shortest
  distance: the lens group in front of it moves for focusing. For an object at infinity it must be
  4.484: this value is calculated from the printed focal lengths. With it all three focal lengths
  fit, and so do the magnifications of the lens groups that the patent prints. Examples 5, 6, 8 and
  11 print a value of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
