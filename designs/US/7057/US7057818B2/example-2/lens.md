# Zoom lens, 12 elements, 5.88 to 56.67 mm, f/2.88 to 3.06

- lens: US7057818B2/example-2
- source: US7057818B2
- example: Numerical example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.88 to 56.67
- f_number: 2.88 to 3.06
- half_field_deg: 29.45 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 5.88 to 56.67 mm at f/2.88 to
3.06, with a half field of 29.45 to 3.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.88 | 2.88 | 29.45 | 0.8 | 21.6 | 7.4 | 2.2 | 7.105145 |
| 2 | 27.24 | not given | not given | 16.15 | 4.95 | 5.79 | 7.35 | 7.106317 |
| 3 | 56.67 | 3.06 | 3.35 | 21.29 | 1.8 | 10.8 | 1.8 | 7.096316 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.476 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 26.273 | 4.1 | 1.48749 / 70.2 | element 2 |
| 3 | -145.911 | 0.2 | air |  |
| 4 | 22.798 | 2.8 | 1.772499 / 49.6 | element 3 |
| 5 | 68.407 | d5 | air |  |
| 6 | 44.103 | 0.7 | 1.834 / 37.2 | element 4 |
| 7 | 6.123 | 2.97 | air |  |
| 8 | -18.136 | 0.6 | 1.806098 / 40.9 | element 5 |
| 9 | 34.016 | 0.66 | air |  |
| 10 | 14.87 | 2.5 | 1.84666 / 23.9 | element 6 |
| 11 | -14.834 | 0.6 | 1.806098 / 40.9 | element 7 |
| 12 | 85.171 | d12 | air |  |
| 13 | infinity | 1.4 | air | stop |
| 14 | 9.542 | 2.6 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -235.483 | 2.16 | air | asphere |
| 16 | 15.882 | 0.6 | 1.84666 / 23.9 | element 9 |
| 17 | 8.692 | 0.82 | air |  |
| 18 | 81.296 | 1.4 | 1.48749 / 70.2 | element 10 |
| 19 | -27.905 | 1.11 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 17.184 | 2.6 | 1.696797 / 55.5 | element 11 |
| 22 | -15.751 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -61.091 | d23 | air |  |
| 24 | infinity | 2.8 | 1.51633 / 64.1 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0.0408964 | -1.34146E-04 | -4.72848E-05 | -3.80822E-05 | 8.26264E-06 | -1.25032E-06 | 7.28112E-08 | -1.61077E-09 |
| 15 | 500 | -3.35471E-05 | -4.34217E-05 | 2.73743E-05 | -4.35126E-06 | 1.79087E-08 | -1.90457E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.88 | mm | 0.0235 | printed | Numerical example 2 in text.md |
| f_2 | focal length | position 2 | 27.24 | mm | 0.109 | printed | Numerical example 2 in text.md |
| f_3 | focal length | position 3 | 56.67 | mm | 0.227 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
