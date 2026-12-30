# Zoom lens, 5 elements, 39.3 to 67 mm, f/5 to 8.52

- lens: US5982560A/table-5
- source: US5982560A
- example: TABLE 5 and TABLE 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.3 to 67
- f_number: 5 to 8.52
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Samsung for a compact camera, 39.3 to 67 mm. A positive group of three lenses
stands in front of a negative group of two; the fourth lens is plastic with one aspheric surface.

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
| 1 | 39.3 | 5 | 11.25 | 10.87 |
| 2 | 67 | 8.52 | 2.2 | 40.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.603 | 1.98 | 1.68893 / 31.18 | element 1 |
| 2 | 208.814 | 0.51 | air |  |
| 3 | -24.508 | 2.02 | 1.80627 / 25.37 | element 2 |
| 4 | 12.86 | 1.83 | air |  |
| 5 | 36.546 | 2.96 | 1.66755 / 41.93 | element 3 |
| 6 | -13.503 | 1.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -26.773 | 3 | 1.59048 / 39.69 | element 4, asphere |
| 9 | -19.811 | 4.45 | air |  |
| 10 | -10.766 | 1 | 1.78831 / 47.39 | element 5 |
| 11 | -25.908 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -32.6826237535 | -1.489681955055E-04 | 3.902491517316E-06 | -4.526322383692E-08 | -2.786127340988E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.1 | printed | TABLE 5 and TABLE 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.87 | mm | 0.1 | printed | TABLE 5 and TABLE 6 in text.md |
| f_2 | focal length | position 2 | 67 | mm | 0.1 | printed | TABLE 5 and TABLE 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.83 | mm | 0.1 | printed | TABLE 5 and TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
