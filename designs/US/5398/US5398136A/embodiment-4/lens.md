# Photographic lens, 5 elements, 24.3 mm, f/4.62

- lens: US5398136A/embodiment-4
- source: US5398136A
- example: Embodiment 4 in text.md
- type: photographic lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.3
- f_number: 4.62
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Minolta Co., Ltd. from the patent "Photographic lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 24.3 mm at f/4.62.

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
| 1 | -14.775 | 0.9 | 1.67339 / 29.25 | element 1 |
| 2 | 67.471 | 0.7 | air |  |
| 3 | 7.611 | 2.8 | 1.8042 / 46.5 | element 2 |
| 4 | -87.028 | 0.8 | air |  |
| 5 | -17.544 | 1.4 | 1.84666 / 23.62 | element 3, asphere |
| 6 | -25.641 | 1.8 | air | asphere |
| 7 | infinity | 1.8 | air |  |
| 8 | 12.092 | 1.4 | 1.7725 / 49.77 | element 4 |
| 9 | 12.66 | 3.5 | air |  |
| 10 | -5.714 | 1 | 1.65446 / 33.72 | element 5 |
| 11 | -8.392 | 10.716 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -5.8009 | 2.8402E-04 | 3.042E-05 | -1.7113E-06 | 3.4253E-08 | 7.6699E-11 |
| 6 | -2.7925 | 9.2843E-04 | 3.4757E-05 | -1.3415E-06 | 2.1137E-08 | 1.6438E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.3 | mm | 0.0972 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 10.716 | mm | 0.03 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts an aperture between the front and the rear lens unit. Surface 7 is the plane
  row of the table in this space.
- Misprint corrected: the radius of the first surface is -14.775, the patent text has -14.175. With
  it the printed focal length of 24.3 mm follows, and the ratios of table 10: length over focal
  length 1.104 and back focus over focal length 0.441. The light from the axis then is sharp.
- The patent gives epsilon, which is 1 more than the conic constant K of the table here. The back
  focus is the printed ratio of table 10 times 24.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
