# Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7

- lens: US7492526B2/example-1
- source: US7492526B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.455 to 73
- f_number: 2.8 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens, optical apparatus using
the same, and method for varying focal length". It has 11 elements and 2 aspheric surfaces. The
focal length is 6.455 to 73 mm at f/2.8 to 4.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45456 | 2.8 | not given | 1.2377 | 21.35445 | 4.86402 | 4.00252 | 2.865 |
| 2 | 35 | not given | not given | 27.99786 | 5.3778 | 9.52979 | 7.21263 | 2.865 |
| 3 | 73 | 4.7 | not given | 32.49665 | 0.67747 | 22.67821 | 2.29346 | 2.865 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.9448 | 1.3 | 1.90366 / 31.31 | element 1 |
| 2 | 42.155 | 4.3 | 1.49782 / 82.56 | element 2 |
| 3 | -97.0325 | 0.1 | air |  |
| 4 | 34.4091 | 3.4 | 1.74809 / 52.3 | element 3 |
| 5 | 150.4259 | d5 | air |  |
| 6 | -171.0778 | 1 | 1.85049 / 40.19 | element 4 |
| 7 | 6.4551 | 2.7 | air | asphere |
| 8 | -16.1874 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 89.2268 | 0.2 | air |  |
| 10 | 18.8489 | 2 | 1.84666 / 23.82 | element 6 |
| 11 | -30.5859 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 14.6189 | 2 | 1.58313 / 59.56 | element 7, asphere |
| 14 | -54.6567 | 0.1 | air |  |
| 15 | 6.8556 | 2.4 | 1.49782 / 82.56 | element 8 |
| 16 | 178.8279 | 1.5 | air |  |
| 17 | -42.7757 | 1 | 1.90366 / 31.31 | element 9 |
| 18 | 6.8594 | 1 | air |  |
| 19 | 61.701 | 1.5 | 1.58313 / 59.38 | element 10 |
| 20 | -11.8214 | d20 | air |  |
| 21 | 12.7868 | 1.7 | 1.49782 / 82.56 | element 11 |
| 22 | 54.329 | d22 | air |  |
| 23 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.2695 | 2.6371E-07 | -2.768E-08 |
| 13 | -1.4844 | 2.0123E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45456 | mm | 0.0258 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.865 | mm | 0.0115 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.865 | mm | 0.0175 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 73 | mm | 0.292 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.865 | mm | 0.0365 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07492526-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 2.89357), `bf_2`
  (calculated 2.89379). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
