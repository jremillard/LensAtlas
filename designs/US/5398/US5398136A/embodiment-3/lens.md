# Photographic lens, 5 elements, 24.3 mm, f/3.62

- lens: US5398136A/embodiment-3
- source: US5398136A
- example: Embodiment 3 in text.md
- type: photographic lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.3
- f_number: 3.62
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Minolta Co., Ltd. from the patent "Photographic lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 24.3 mm at f/3.62.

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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.318 | 1.2 | 1.75 / 25.14 | element 1 |
| 2 | 30.09 | 1 | air |  |
| 3 | 8.045 | 3 | 1.801 / 46.54 | element 2 |
| 4 | 135.821 | 1 | air |  |
| 5 | 125.864 | 1 | 1.5834 / 30.23 | element 3 |
| 6 | 17.063 | 1 | air | asphere |
| 7 | infinity | 2.6 | air |  |
| 8 | 77.417 | 2.5 | 1.5834 / 30.23 | element 4 |
| 9 | -11.179 | 4.2 | air | asphere |
| 10 | -7.309 | 1.8 | 1.75 / 25.14 | element 5 |
| 11 | -26.526 | 8.991 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 10.112 | 5.9605E-04 | 1.9307E-05 | -2.2686E-07 | 1.6149E-08 | -3.7848E-13 |
| 9 | 1.1325 | -1.3427E-06 | -4.297E-06 | 5.2512E-08 | -1.7889E-09 | 1.3792E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.3 | mm | 0.0972 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 8.991 | mm | 0.03 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts an aperture between the front and the rear lens unit. Surface 7 is the plane
  row of the table in this space.
- Misprint corrected: the radius of the last surface is -26.526, the patent text has -23.526. With
  it the printed focal length of 24.3 mm follows, and the ratios of table 10: length over focal
  length 1.165 and back focus over focal length 0.370. The light from the axis then is sharp.
- The patent gives epsilon, which is 1 more than the conic constant K of the table here. The back
  focus is the printed ratio of table 10 times 24.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
