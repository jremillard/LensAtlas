# Projection lens for a television tube, 140.6 mm

- lens: US5642229A/embodiment-5
- source: US5642229A
- example: Embodiment 5 (Tables 10 and 11), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Mitsubishi Electric, from the patent "Projection lens unit". It
throws the picture of a bright one-color tube on a large screen. It has eight lenses in three
groups, two of them negative lenses at the tube. Their distance is changed for other screen sizes.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2823.058 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.016 | 12 | 1.4920 / 55.4 | asphere |
| 2 | 186.897 | 29.654 | air | asphere |
| 3 | -243.808 | 4 | 1.5891 / 61.3 |  |
| 4 | -3107.955 | 12.961 | air |  |
| 5 | 188.769 | 23.565 | 1.5891 / 61.3 |  |
| 6 | -277.965 | 16.409 | air |  |
| 7 | 221.41 | 25 | 1.5891 / 61.3 |  |
| 8 | -969.535 | 6.514 | air |  |
| 9 | 406.147 | 10.5 | 1.4920 / 55.4 | asphere |
| 10 | 2875.103 | 41.808 | air | asphere |
| 11 | 117.438 | 6.3 | 1.4920 / 55.4 | asphere |
| 12 | 176.038 | 23.779 | air | asphere |
| 13 | -70.46 | 4 | 1.5168 / 64.2 |  |
| 14 | -83.368 | 8.047 | air |  |
| 15 | -80 | 3.5 | 1.6200 / 36.3 |  |
| 16 | infinity | 15 | 1.3997 | cooling liquid |
| 17 | infinity | 7 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.194873 | 6.49213E-08 | 3.75849E-12 | 5.49921E-15 | -2.16561E-18 |
| 2 | 1.952699 | 3.14388E-07 | 2.48822E-11 | 1.03537E-14 | -2.56833E-18 |
| 9 | -50 | -8.39426E-08 | 2.301E-11 | -1.70235E-15 | -5.88434E-19 |
| 10 | -50 | -4.09842E-07 | 6.48786E-11 | -7.57815E-15 | 3.24143E-20 |
| 11 | -4.128585 | -7.25796E-07 | -1.85206E-10 | -1.55772E-13 | 4.60418E-17 |
| 12 | -28.367727 | -8.81716E-08 | -5.03473E-10 | -4.10296E-14 | 2.74453E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 7 | mm | 1.5 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 140.6 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
