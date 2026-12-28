# Zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.8 to 4.7

- lens: US6870688B2/example-1
- source: US6870688B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 21.3
- f_number: 2.8 to 4.7
- half_field_deg: 38.7 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 7.4 to 21.3 mm at f/2.8 to 4.7, with a half field of 38.7 to
15.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 7.4 | 2.8 | 38.7 | 25.0716 | 6.7504 | 1.0272 |
| 2 | 12.5 | 3.5 | 24.9 | 11.2706 | 12.5982 | 1.0273 |
| 3 | 21.3 | 4.7 | 15.1 | 3 | 22.6956 | 1.0196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.0783 | 1.5 | 1.74014 / 49.18 | element 1 |
| 2 | 7.6961 | 5.8 | air | asphere |
| 3 | -155.8785 | 0.9 | 1.58913 / 61.18 | element 2 |
| 4 | 31.7824 | 0.55 | air |  |
| 5 | 16.8801 | 2.2 | 1.80518 / 25.43 | element 3 |
| 6 | 44.0584 | d6 | air |  |
| 7 | infinity | 1.9 | air | stop |
| 8 | 8.8511 | 2.45 | 1.6935 / 53.22 | element 4, asphere |
| 9 | -166.6376 | 0.1 | air |  |
| 10 | 13.4713 | 2.3 | 1.713 / 53.85 | element 5 |
| 11 | -13.4713 | 0.9 | 1.8044 / 39.59 | element 6 |
| 12 | 6.8062 | 0.8 | air |  |
| 13 | 22.1392 | 0.9 | 1.834 / 37.17 | element 7 |
| 14 | 6.5885 | 2.45 | 1.60311 / 60.68 | element 8 |
| 15 | -34.6543 | d15 | air |  |
| 16 | 17.0899 | 2.4 | 1.58313 / 59.62 | element 9, asphere |
| 17 | 46.4912 | 1.8 | air |  |
| 18 | infinity | 2.76 | 1.4585 / 68 |  |
| 19 | infinity | 1.441 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9 | 1.2731E-04 | 1.3432E-06 | -7.3559E-09 | 1.3054E-10 |
| 8 | 0 | -1.1327E-04 | -1.12E-06 | 1.6579E-08 | -7.0021E-10 |
| 16 | 0 | -2.5282E-05 | 1.9286E-06 | -4.8517E-08 | 5.5036E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.051 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.0272 | mm | 0.006 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0273 | mm | 0.00625 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 21.3 | mm | 0.0852 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.0196 | mm | 0.0106 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06870688-1.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
