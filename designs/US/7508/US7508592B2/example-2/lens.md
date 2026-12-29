# Zoom lens, 16 elements, 24.78 to 67.7 mm, f/2.91

- lens: US7508592B2/example-2
- source: US7508592B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.78 to 67.7
- f_number: 2.91
- half_field_deg: 41.1 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 3
aspheric surfaces. The focal length is 24.78 to 67.7 mm at f/2.91, with a half field of 41.1 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.78 | 2.91 | 41.1 | 47.46 | 1.35 | 16.24 | 1.4 | 41.8794 |
| 2 | 51.92 | 2.91 | 22.14 | 9.09 | 19.1 | 6.48 | 14.23 | 41.8381 |
| 3 | 67.7 | 2.91 | 17.7 | 1.87 | 26.58 | 1.6 | 23.79 | 41.9064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.62 | 3.2 | 1.744429 / 49.52 | element 1 |
| 2 | 26.88 | 14.95 | air | asphere |
| 3 | -140 | 2.2 | 1.618 / 63.33 | element 2 |
| 4 | 164.53 | 0.2 | air |  |
| 5 | 53.97 | 4 | 1.84666 / 23.78 | element 3 |
| 6 | 75.6 | d6 | air |  |
| 7 | 59.74 | 0.1 | 1.55389 / 38.09 | element 4, asphere |
| 8 | 62.41 | 5 | 1.772499 / 49.6 | element 5 |
| 9 | -762.32 | 6 | air |  |
| 10 | 113.72 | 1.5 | 1.761821 / 26.52 | element 6 |
| 11 | 30.03 | 8.3 | 1.49782 / 82.56 | element 7 |
| 12 | -315.2 | 7.35 | air |  |
| 13 | 60.55 | 4.84 | 1.882997 / 40.76 | element 8 |
| 14 | -474.6 | d14 | air |  |
| 15 | infinity | 1.65 | air | stop |
| 16 | -1292.82 | 3.05 | 1.84666 / 23.78 | element 9 |
| 17 | -36.86 | 1.15 | 1.729157 / 54.68 | element 10 |
| 18 | 54.86 | 3.3 | air |  |
| 19 | -39.1 | 1.15 | 1.729157 / 54.68 | element 11 |
| 20 | -139.4 | d20 | air |  |
| 21 | 285.08 | 1.2 | 1.805181 / 25.42 | element 12 |
| 22 | 46.73 | 7.11 | 1.49782 / 82.56 | element 13 |
| 23 | -32.76 | 0.2 | air |  |
| 24 | 508.57 | 2.8 | 1.51633 / 64.14 | element 14 |
| 25 | -127.81 | d25 | air | asphere |
| 26 | 39.24 | 5.05 | 1.49782 / 82.56 | element 15 |
| 27 | 599.11 | 1.4 | 1.805181 / 25.42 | element 16 |
| 28 | 74.82 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.1438 | 3.8749E-06 | -2.261E-10 | 6.0954E-12 | -8.9785E-15 | 6.529E-18 |
| 7 | -1.4588 | -2.4347E-07 | -1.2907E-10 | 1.7953E-12 | -1.973E-15 | 0 |
| 25 | 12.3795 | 3.3574E-06 | 3.1407E-09 | -8.1398E-12 | 1.4058E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.78 | mm | 0.0991 | printed | the lens table of Example 2 |
| f_2 | focal length | position 2 | 51.92 | mm | 0.208 | printed | the lens table of Example 2 |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007508592_Example02P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
