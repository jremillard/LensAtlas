# Wide projection lens with two groups far apart, table 3

- lens: US6188523B1/table-3
- source: US6188523B1
- example: Table 3, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for a projector with a slanted panel, by Samsung. The two groups are so far apart that a
mirror can fold the light between them. The light passes only one half of the lens. The other half
can be cut off, to save space.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -329.317 | 5.5 | 1.492/57.1 | asphere |
| 2 | 38.141 | 16.157 | air | asphere |
| 3 | 157.637 | 5.5 | 1.492/57.1 | asphere |
| 4 | 82.975 | 10.458 | air | asphere |
| 5 | -124.47 | 3.5 | 1.603/60.7 |  |
| 6 | 61.627 | 32.645 | air |  |
| 7 | 108.304 | 6.88 | 1.923/20.9 |  |
| 8 | infinity | 96.448 | air |  |
| 9 | infinity | 0.867 | air | stop |
| 10 | 96.969 | 14.956 | 1.497/81.6 |  |
| 11 | -46.354 | 3.5 | 1.806/40.7 |  |
| 12 | 115.154 | 1.488 | air |  |
| 13 | 106.63 | 11.321 | 1.492/57.1 | asphere |
| 14 | -76.609 | 0.1 | air | asphere |
| 15 | infinity | 11.403 | 1.603/60.7 |  |
| 16 | -66.319 | 4.5 | 1.755/27.5 |  |
| 17 | infinity | 16.876 | 1.603/60.7 |  |
| 18 | -55.738 | 0.1 | air |  |
| 19 | 105.067 | 14.44 | 1.670/47.2 |  |
| 20 | -124.434 | 4 | air |  |
| 21 | infinity | 30.741 | 1.517/64.2 |  |
| 22 | infinity | 1.034 | air |  |
| 23 | infinity | 27.184 | 1.517/64.2 |  |
| 24 | infinity | 1.843 | air |  |
| 25 | infinity | 0.675 | 1.523/63.0 |  |
| 26 | infinity | 0.001 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.64015E-06 | -3.56449E-09 | 1.18344E-12 | -9.73954E-17 |
| 2 | 0 | -7.77681E-07 | 6.41805E-09 | -1.23508E-11 | 3.13638E-15 |
| 3 | 0 | -7.05832E-06 | 2.52548E-09 | -2.72325E-13 | 1.72113E-16 |
| 4 | 0 | -1.64658E-06 | 3.82232E-09 | -1.22384E-12 | 7.94269E-15 |
| 13 | 0 | -6.83769E-07 | -3.25706E-09 | 6.38592E-12 | -5.40434E-15 |
| 14 | 0 | 2.66751E-06 | -2.39591E-09 | 5.30429E-12 | -4.29706E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface |  | 0.001 | mm | 0.2 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length. It is 10.51 mm from the table. The proof for the table: the
  picture lies 0.15 mm from the last printed distance, and the light on the axis meets within 0.003
  mm at F/20.
- The patent does not name the letters A, B, C, D of the aspheric terms. They are A4, A6, A8, A10:
  with these the light meets.
- The table was read by an AI from the text of the patent and traced before it was taken.
