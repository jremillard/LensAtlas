# Zoom lens, 7 elements, 5.3 to 15 mm, f/3.49 to 6.15

- lens: US6349002B1/embodiment-7
- source: US6349002B1
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15
- f_number: 3.49 to 6.15
- half_field_deg: 31.3 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system and imaging
apparatus equipped with thereof". It has 7 elements and 1 aspheric surface. The focal length is 5.3
to 15 mm at f/3.49 to 6.15, with a half field of 31.3 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.3 | 3.49 | 31.3 | 18.04385 | 3.80248 | 2.931928 |
| 2 | 8.9 | 4.46 | 18.75 | 9.59417 | 7.99328 | 2.931998 |
| 3 | 15 | 6.15 | 11 | 4.52069 | 15.10342 | 2.932146 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.9976 | 2.5 | 1.80518 / 25.43 | element 1 |
| 2 | -25.3399 | 0.8 | 1.66672 / 48.31 | element 2 |
| 3 | 7.6532 | d3 | air |  |
| 4 | infinity | 1.6 | air | stop |
| 5 | 17.6342 | 1 | 1.804 / 46.58 | element 3 |
| 6 | -24.2545 | 0.1 | air |  |
| 7 | 5.8985 | 2 | 1.804 / 46.58 | element 4 |
| 8 | 58.1685 | 0.75 | 1.80518 / 25.43 | element 5 |
| 9 | 4.2769 | d9 | air |  |
| 10 | 10.6164 | 2 | 1.58313 / 59.44 | element 6, asphere |
| 11 | -32.4581 | 0.3 | air |  |
| 12 | infinity | 2.17 | 1.5168 / 64.2 | element 7 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -5.09778E-04 | 4.10054E-05 | -2.66028E-06 | 5.65286E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.0356 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focus Bf = 2.102 is 0.83 mm shorter than the paraxial back focus of the printed
  table at all three positions; it was not used.
- The table was read by an AI from the text of the patent and traced before it was taken.
