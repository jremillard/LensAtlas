# Zoom lens, 18 elements, 16.4 to 83 mm, f/3.6 to 5.7

- lens: US7492524B2/example-1
- source: US7492524B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 83
- f_number: 3.6 to 5.7
- half_field_deg: 43.35 to 9.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, method for
vibration reduction, and method for varying focal length". It has 18 elements and 3 aspheric
surfaces. The focal length is 16.4 to 83 mm at f/3.6 to 5.7, with a half field of 43.35 to 9.95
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 3.6 | 43.35 | 2.17905 | 19.76656 | 7.69778 | 38.57713 |
| 2 | 24.2 | 4.5 | 31.2 | 9.29038 | 12.67294 | 4.92538 | 47.10464 |
| 3 | 83 | 5.7 | 9.95 | 35.23893 | 1.20078 | 1 | 73.28825 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.726 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 58.558 | 6.221 | 1.772499 / 49.6 | element 2 |
| 3 | 826.359 | 0.1 | air |  |
| 4 | 46.796 | 4.36 | 1.804 / 46.6 | element 3 |
| 5 | 102.445 | d5 | air |  |
| 6 | 372.183 | 0.2 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 93.131 | 1.2 | 1.834807 / 42.7 | element 5 |
| 8 | 11.766 | 6.314 | air |  |
| 9 | -27.242 | 1.2 | 1.834807 / 42.7 | element 6 |
| 10 | 47.86 | 0.49 | air |  |
| 11 | 34.246 | 3.715 | 1.84666 / 23.8 | element 7 |
| 12 | -26.693 | 0.635 | air |  |
| 13 | -19.148 | 1.2 | 1.834 / 37.2 | element 8 |
| 14 | -39.779 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | -425.372 | 2.224 | 1.48749 / 70.4 | element 9 |
| 17 | -19.527 | 0.1 | air |  |
| 18 | 18.849 | 3.279 | 1.48749 / 70.4 | element 10 |
| 19 | -22.378 | 1 | 1.882997 / 40.8 | element 11 |
| 20 | -117.992 | 2.5 | air |  |
| 21 | -28.515 | 0.15 | 1.55389 / 38.1 | element 12, asphere |
| 22 | -30.597 | 1 | 1.834807 / 42.7 | element 13 |
| 23 | 19.08 | 2.431 | 1.72825 / 28.5 | element 14 |
| 24 | -100.146 | 2 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 32.711 | 4.269 | 1.84666 / 23.8 | element 15 |
| 27 | 19.344 | 7.251 | 1.49782 / 82.5 | element 16 |
| 28 | -28.413 | 0.2 | air |  |
| 29 | -197.723 | 3.007 | 1.49782 / 82.5 | element 17 |
| 30 | -31.076 | 2 | 1.766098 / 46.6 | element 18 |
| 31 | -54.725 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 16.1808 | 4.0784E-05 | -1.4707E-07 | 1.7349E-10 | 3.5061E-12 | -2.4029E-14 | 5.1556E-17 |
| 21 | 1.7193 | 3.1743E-05 | 8.2233E-08 | 0 | 0 | 0 | 0 |
| 31 | 5.4334 | 1.6503E-05 | -5.2706E-09 | 5.365E-10 | -5.2969E-12 | 2.0134E-14 | -1.8195E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.57713 | mm | 0.154 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 24.2 | mm | 0.0968 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.10464 | mm | 0.188 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.28825 | mm | 0.293 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07492524-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
