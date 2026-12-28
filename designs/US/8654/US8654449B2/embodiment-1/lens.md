# Projection lens, 15 elements, 33.96 to 57.87 mm, f/2 to 2.84

- lens: US8654449B2/embodiment-1
- source: US8654449B2
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.96 to 57.87
- f_number: 2 to 2.84
- half_field_deg: 21.05 to 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image projection
apparatus including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 33.96
to 57.87 mm at f/2 to 2.84, with a half field of 21.05 to 12.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d14 | d17 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 33.96 | 2 | 21.05 | 32.87 | 25.88 | 5.13 | 1.61 | 1.02 | 7.2193 |
| 2 | 45.87 | 2.42 | 15.9 | 13.46 | 18.76 | 7.93 | 7.12 | 19.25 | 6.9212 |
| 3 | 57.87 | 2.84 | 12.8 | 3.56 | 5.6 | 7.71 | 19.05 | 30.59 | 6.5603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.68 | 4 | 1.8052 / 25.46 | element 1 |
| 2 | 22.02 | 8.51 | air |  |
| 3 | 118.76 | 2.5 | 1.58315 / 59.38 | element 2, asphere |
| 4 | 37.14 | 7.99 | air | asphere |
| 5 | -42.73 | 1.8 | 1.4875 / 70.24 | element 3 |
| 6 | 138.99 | 3.45 | 1.8052 / 25.42 | element 4 |
| 7 | -171.36 | 2.78 | air |  |
| 8 | -174.68 | 3 | 1.7292 / 54.68 | element 5 |
| 9 | -67.23 | d9 | air |  |
| 10 | 55.15 | 4.35 | 1.7292 / 54.68 | element 6 |
| 11 | 207.97 | d11 | air |  |
| 12 | 53.26 | 3.3 | 1.8052 / 25.42 | element 7 |
| 13 | 225.33 | 5 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -437.4 | 1.5 | 1.6989 / 30.13 | element 8 |
| 16 | 26.6 | 5.8 | 1.5163 / 64.14 | element 9 |
| 17 | -122.85 | d17 | air |  |
| 18 | 36.91 | 6.25 | 1.5163 / 64.14 | element 10 |
| 19 | -57.78 | 2.3 | 1.6727 / 32.17 | element 11 |
| 20 | 29.73 | 6.78 | air |  |
| 21 | -20.4 | 1.35 | 1.7205 / 34.71 | element 12 |
| 22 | 113.12 | 8.1 | 1.4875 / 70.24 | element 13 |
| 23 | -26.4 | 0.5 | air |  |
| 24 | 152.66 | 8.05 | 1.497 / 81.54 | element 14 |
| 25 | -37.56 | d25 | air |  |
| 26 | 76.96 | 4.6 | 1.8081 / 22.76 | element 15 |
| 27 | -484.37 | 1.5 | air |  |
| 28 | infinity | 39.24 | 1.5163 / 64.14 |  |
| 29 | infinity | 19.5 | 1.8052 / 25.43 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.889E-06 | -6.121E-09 | 5.727E-11 | -2.192E-13 | 2.08E-16 |
| 4 | 0 | -9.881E-06 | -1.496E-08 | 7.921E-11 | -3.388E-13 | 3.649E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.96 | mm | 0.136 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 45.87 | mm | 0.183 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 57.87 | mm | 0.231 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08654449-1.zmx` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
