# Wide-angle lens, 6 elements, 2.036 mm

- lens: US9429739B2/embodiment-2
- source: US9429739B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.036
- half_field_deg: 82.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements and 3 aspheric surfaces. The focal length is 2.036 mm, with a half field of 82.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter 0.8326.
- Half field: 82.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.339 | 2.2 | 1.7725 / 51.6 | element 1 |
| 2 | 3.2 | 3.191 | air |  |
| 3 | 74.576 | 0.8 | 1.535 / 54.71 | element 2 |
| 4 | 2.597 | 1.16 | air | asphere |
| 5 | 9.622 | 2 | 1.6142 / 29.58 | element 3, asphere |
| 6 | -6.159 | 1.489 | air |  |
| 7 | infinity | 1.1 | air |  |
| 8 | infinity | 1.09 | air | stop |
| 9 | 41.09 | 1.345 | 1.5913 / 63.14 | element 4, asphere |
| 10 | -4.32 | 0.1 | air |  |
| 11 | 9.71 | 0.55 | 1.9429 / 17.9 | element 5 |
| 12 | 4.583 | 3.76 | 1.4388 / 90.95 | element 6 |
| 13 | -5.664 | 2.1 | air |  |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.482909622 | -2.60575E-03 | -7.4802228E-04 | 1.7268449E-05 | -4.4051336E-06 |
| 5 | 0 | -2.676009E-04 | -4.1678164E-04 | 7.1327382E-05 | -4.81105E-06 |
| 9 | 0 | -5.077612E-03 | 1.2955517E-03 | -4.4681899E-04 | 5.8194312E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.036 | mm | 0.00814 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, stop.
- The patent has two stops (surfaces 7 and 8); the first stop ST21 on surface 8 is taken as the
  aperture stop.
- Aperture: the plots of the patent are labelled with half of this pupil diameter.
