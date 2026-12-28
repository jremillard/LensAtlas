# Zoom lens, 16 elements, 10.51 to 107.09 mm, f/3.28 to 5.96

- lens: US7672063B2/embodiment-1
- source: US7672063B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 3.28 to 5.96
- half_field_deg: 40.51 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped with the
zoom lens and method for forming an image of an object and varying a focal length". It has 16
elements and 3 aspheric surfaces. The focal length is 10.51 to 107.09 mm at f/3.28 to 5.96, with a
half field of 40.51 to 4.49 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d30 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 3.28 | 40.505 | 1.3 | 23.6285 | 6.6447 | 7.5 | 0.5 |
| 2 | 26.5 | 4.21 | 17.445 | 11.3721 | 9.3108 | 3.5657 | 24.8227 | 0.5001 |
| 3 | 70 | 5.68 | 6.835 | 25.3721 | 3.2698 | 1.404 | 44.1431 | 0.5 |
| 4 | 107.09 | 5.96 | 4.49 | 31.5703 | 1.3 | 0.5 | 47.5279 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.7179 | 1.2 | 1.94594 / 17.98 | element 1 |
| 2 | 43.838 | 4.6 | 1.497 / 81.54 | element 2 |
| 3 | -367.5545 | 0.5 | air |  |
| 4 | 39.5427 | 2.7 | 1.6516 / 58.55 | element 3 |
| 5 | 80.5219 | d5 | air |  |
| 6 | -1072.9737 | 1 | 1.75512 / 45.6 | element 4 |
| 7 | 11.4869 | 3.5 | air | asphere |
| 8 | -129.1434 | 0.85 | 1.755 / 52.32 | element 5 |
| 9 | 16.0558 | 0.1 | air |  |
| 10 | 15.7169 | 3.83 | 1.8081 / 22.76 | element 6 |
| 11 | -40.6186 | 0.45 | air |  |
| 12 | -29.167 | 0.85 | 1.72916 / 54.68 | element 7 |
| 13 | 37.3505 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 20.4345 | 2.4 | 1.603 / 65.44 | element 8 |
| 16 | -23.7829 | 0.15 | air |  |
| 17 | 67.0784 | 3.1 | 1.497 / 81.54 | element 9 |
| 18 | -13.2031 | 0.8 | 1.883 / 40.76 | element 10 |
| 19 | 464.3896 | 1.39 | air |  |
| 20 | -11.0324 | 1.01 | 1.8061 / 40.73 | element 11 |
| 21 | -15.5968 | d21 | air | asphere |
| 22 | 18.1935 | 2.98 | 1.60602 / 57.44 | element 12 |
| 23 | -22.9294 | 0.55 | air | asphere |
| 24 | 21.3242 | 2.66 | 1.603 / 65.44 | element 13 |
| 25 | -27.0468 | 0.8 | 1.7725 / 49.6 | element 14 |
| 26 | 12.6639 | 12.09 | air |  |
| 27 | 80.9271 | 2.51 | 1.48749 / 70.23 | element 15 |
| 28 | -29.6374 | 1.01 | air |  |
| 29 | -16.8042 | 0.8 | 1.94594 / 17.98 | element 16 |
| 30 | -18.2129 | d30 | air |  |
| 31 | infinity | 1 | 1.5168 / 64.12 |  |
| 32 | infinity | 1.5 | air |  |
| 33 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 34 | infinity | 0.4 | air |  |
| 35 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -2.2807 | 1.5442E-04 | -3.9805E-07 | 2.0078E-09 | -3.0622E-12 |
| 21 | 0.5135 | -4.1888E-05 | -4.357E-07 | -1.2708E-09 | 4.6435E-11 |
| 23 | 7.5733 | 1.8664E-04 | 1.2542E-06 | -1.7918E-08 | 4.8392E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5001 | mm | 0.0132 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | the lens table of Embodiment 1 |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.5 | mm | 0.0535 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07672063-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- **Doubtful values:** the table gives other values than these: `bf_2` (calculated 0.477424), `bf_3`
  (calculated 0.441902), `bf_4` (calculated 0.424813). A number in the table or the printed value
  may be misprinted, or it is rounded differently.
