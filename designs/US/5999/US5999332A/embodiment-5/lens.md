# Camera lens, 4 elements, 100 mm

- lens: US5999332A/embodiment-5
- source: US5999332A
- example: Embodiment 5, tables 9 and 10 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Compact wide-angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1989 behind surface 6, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 18 mm
  for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.8282 | 1.691 | 1.76182 / 26.5 | element 1 |
| 2 | -72.8387 | 0.3979 | air |  |
| 3 | 17.0093 | 5.3712 | 1.49023 / 57.6 | element 2, asphere |
| 4 | 17.6041 | 3.3836 | air |  |
| 5 | 64.3164 | 4.9727 | 1.713 / 53.9 | element 3 |
| 6 | -52.9223 | 24.6687 | air |  |
| 7 | -28.8891 | 3.581 | 1.49023 / 57.6 | element 4, asphere |
| 8 | -80.5445 | 55.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.42284 | 1.05924E-06 | -1.5692E-11 | -1.95184E-17 | -1.33124E-23 |
| 7 | -2.17647 | -1.36435E-05 | 6.20098E-11 | 2.89789E-16 | 1.46221E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5, tables 9 and 10 in text.md |
| bf | paraxial focus from the last surface |  | 55.487 | mm | 0.6 | printed | Embodiment 5, tables 9 and 10 in text.md |
| f_F | focal length of the front lens group, surfaces 1 to 6 |  | 61.317 | mm | 0.02 | printed | f_F below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text speaks of an angle of view of about 70 degrees for these lenses, a half field of about 35
  degrees. No number is printed for the single examples.
- The patent prints the distance of the stop as the "position of focus" behind surface 6. The focus
  is not there, so it is read as the place of the stop.
- The K of the patent is 1 for a sphere; 1 is subtracted here.
- The whole system is scaled to a focal length of 100. The printed length from surface 1 to the
  image follows from the table too.
- The table was read by an AI from the text of the patent and traced before it was taken.
