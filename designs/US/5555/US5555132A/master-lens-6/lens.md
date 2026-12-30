# Zoom lens, 10 elements, 4.7 to 46.8 mm, f/1.85

- lens: US5555132A/master-lens-6
- source: US5555132A
- example: Master lens 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.7 to 46.8
- f_number: 1.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-conversion lens and a
zoom lens with it". It has 10 elements and 3 aspheric surfaces. The focal length is 4.7 to 46.8 mm
at f/1.85. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 1.85 | 0.8 | 13.54 | 5.71 | 2.01 | 3.88336 |
| 2 | 46.8 | not given | 13.36 | 0.98 | 4.6 | 3.12 | 2.807862 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.099 | 0.9 | 1.805177 / 25.4 | element 1 |
| 2 | 18.52 | 5.1 | 1.58913 / 61.2 | element 2 |
| 3 | -62.45 | 0.12 | air |  |
| 4 | 14.908 | 2.7 | 1.603112 / 60.7 | element 3 |
| 5 | 38.64 | d5 | air |  |
| 6 | 38.64 | 0.6 | 1.772499 / 49.6 | element 4 |
| 7 | 5.694 | 2.13 | air |  |
| 8 | -6.668 | 0.8 | 1.66547 / 55.2 | element 5 |
| 9 | 6.668 | 1.9 | 1.79925 / 24.5 | element 6 |
| 10 | 82.608 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 7.805 | 3 | 1.60602 / 57.4 | element 7, asphere |
| 13 | -21.52 | 1.39 | air | asphere |
| 14 | 18.622 | 0.7 | 1.84666 / 23.9 | element 8 |
| 15 | 8.379 | d15 | air |  |
| 16 | 9.2 | 0.8 | 1.84666 / 23.9 | element 9 |
| 17 | 6.12 | 2.9 | 1.60602 / 57.4 | element 10 |
| 18 | -29.003 | d18 | air | asphere |
| 19 | infinity | 4 | 1.51633 / 64.1 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.914068 | -8.76743E-05 | -6.30037E-07 | 8.86838E-08 | -3.26086E-09 |
| 13 | -0.860167 | 1.20432E-04 | -2.0171E-06 | 8.72027E-08 | -3.17966E-09 |
| 18 | -1.19338 | 2.424495E-04 | 1.10516E-06 | 1.5174E-07 | -5.90709E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.075 | printed | Master lens 6 in text.md |
| f_2 | focal length | position 2 | 46.8 | mm | 0.187 | printed | Master lens 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens behind the converters, without a converter. Its surfaces 1 to 20 are surfaces 5 to
  24 of the patent.
- The zoom distances are those of table 1, printed for the lens with a converter. The printed focal
  lengths of table 1, 3.92 and 38.37 mm, are 0.82 times those calculated here (4.765 and 46.69 mm).
  The nominal wide-angle focal length is printed as 4.7 mm; `f_1` is rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
