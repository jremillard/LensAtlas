# Zoom lens, 11 elements, 28.9 to 77.37 mm, f/3.3 to 5.8

- lens: US5991091A/example-1
- source: US5991091A
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.37
- f_number: 3.3 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having vibration compensating
function". It has 11 elements and 1 aspheric surface. The focal length is 28.9 to 77.37 mm at f/3.3
to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d15 | d18 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.3 | 32.5 | 0.5 | 1 | 2.5 | 37.74902 |
| 2 | 50 | not given | 11.58 | 0.5 | 8.49 | 12.64 | 37.77665 |
| 3 | 77.37 | 5.8 | 1.44 | 0.5 | 21.5 | 22.5 | 37.82645 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.37 | 3.8 | 1.60311 / 60.7 | element 1 |
| 2 | -1223.08 | 0.2 | air |  |
| 3 | 74.35 | 1.5 | 1.8061 / 41 | element 2 |
| 4 | 19.28 | 9.2 | air |  |
| 5 | -347.13 | 1.3 | 1.713 / 53.8 | element 3 |
| 6 | 40.29 | 0.2 | air |  |
| 7 | 29 | 5.1 | 1.80518 / 25.4 | element 4 |
| 8 | 128.02 | d8 | air |  |
| 9 | 32.92 | 3 | 1.7725 / 49.6 | element 5 |
| 10 | 875.99 | 0.2 | air |  |
| 11 | 14.97 | 3.5 | 1.8061 / 41 | element 6 |
| 12 | 32.28 | 1.3 | air |  |
| 13 | 50.11 | 1.3 | 1.80518 / 25.4 | element 7 |
| 14 | 11.87 | 3.5 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 38.5 | 1 | 1.76182 / 26.5 | element 8 |
| 17 | 19.03 | 2.8 | 1.60562 / 43.7 | element 9 |
| 18 | -114.07 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -43.56 | 1.3 | 1.834 / 37.2 | element 10 |
| 21 | 77.98 | 1.5 | air |  |
| 22 | 58.24 | 7 | 1.60342 / 38 | element 11, asphere |
| 23 | -29.05 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -8.395E-06 | 2.51E-08 | -9.796E-11 | 1.624E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 77.37 | mm | 0.309 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the exponents of the aspheric terms are missing in the text ("8.395D 06"). They
  are put back: with them the light comes to a focus at all three positions.
- Surface 19 is a second stop that only cuts stray light.
- The Abbe number of glass 11 stands one line too high in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
