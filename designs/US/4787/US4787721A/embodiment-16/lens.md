# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-16
- source: US4787721A
- example: Embodiment 16 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
6 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.9, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.93 | 9.67 | 1.7725 / 49.77 | element 1 |
| 2 | 83.336 | 7.27 | air |  |
| 3 | -105.855 | 4.46 | 1.75 / 25.14 | element 2 |
| 4 | 185.128 | 7.96 | air |  |
| 5 | 69.504 | 10.98 | 1.6968 / 56.47 | element 3 |
| 6 | -692.592 | 0.43 | air |  |
| 7 | 3585.642 | 4.98 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -130.225 | 12.54 | air |  |
| 9 | 549.529 | 6.04 | 1.67003 / 47.15 | element 5 |
| 10 | -116.02 | 10.06 | air |  |
| 11 | -29.334 | 4.51 | 1.4914 / 57.82 | element 6, asphere |
| 12 | -252.94 | 35.97114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.1318E-06 | 5.617E-10 | -6.0141E-14 | -1.1459E-16 | -1.5091E-19 |
| 11 | 0 | 5.9048E-07 | 7.9552E-10 | 1.069E-11 | -2.2656E-14 | 2.2174E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 7, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The last printed distance of surface 11 from its sphere, -1.1445 at a height of 24.7, does not fit
  the printed terms (-1.1099); all others do.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.041 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
