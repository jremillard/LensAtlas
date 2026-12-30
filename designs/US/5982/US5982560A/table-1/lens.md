# Zoom lens, 5 elements, 39.3 to 67.39 mm, f/5 to 8.57

- lens: US5982560A/table-1
- source: US5982560A
- example: TABLE 1 and TABLE 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.3 to 67.39
- f_number: 5 to 8.57
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Samsung for a compact camera, 39.3 to 67.39 mm. A positive group of three
lenses stands in front of a negative group of two; the fourth lens is plastic with one aspheric
surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 39.3 | 5 | 10.2 | 11.75 |
| 2 | 67.39 | 8.57 | 2.29 | 40.63 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12 | 2.02 | 1.58144 / 40.85 | element 1 |
| 2 | -218.457 | 0.46 | air |  |
| 3 | -19.368 | 3.2 | 1.74002 / 28.16 | element 2 |
| 4 | 12.909 | 1.06 | air |  |
| 5 | 24.429 | 3.06 | 1.65128 / 38.32 | element 3 |
| 6 | -12.96 | 1.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -29.5 | 2.37 | 1.59048 / 39.69 | element 4, asphere |
| 9 | -20.259 | 4.13 | air |  |
| 10 | -9.944 | 1.2 | 1.7859 / 43.93 | element 5 |
| 11 | -25.412 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 2.050659528 | 7.985411037183E-05 | 9.263736323726E-07 | -1.490839119865E-09 | -4.565479843378E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.1 | printed | TABLE 1 and TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.75 | mm | 0.03 | printed | TABLE 1 and TABLE 2 in text.md |
| f_2 | focal length | position 2 | 67.39 | mm | 0.1 | printed | TABLE 1 and TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.63 | mm | 0.03 | printed | TABLE 1 and TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
