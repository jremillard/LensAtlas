# Camera lens, 3 elements, 2.445 mm, f/2.84

- lens: US7027234B2/embodiment-1
- source: US7027234B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.445
- f_number: 2.84
- half_field_deg: 33.42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Image-forming optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 2.445 mm at f/2.84, with a half field of 33.42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air |  |
| 2 | infinity | 0.12 | air |  |
| 3 | 2.867 | 1.36 | 1.525 / 56.2 | element 1, asphere |
| 4 | -0.881 | 0.566055 | air | asphere |
| 5 | -0.369 | 0.4 | 1.584 / 31 | element 2, asphere |
| 6 | -0.61 | 0.270354 | air | asphere |
| 7 | infinity | 0.3 | 1.517 / 64.2 | element 3 |
| 8 | infinity | 0.649646 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.541943 | -1.46695E-01 | -2.44411E-01 | 8.94513E-01 | -5.52653E+00 |
| 4 | -0.32111 | 5.39293E-02 | -1.64926E-01 | 2.60796E-01 | -1.79268E-01 |
| 5 | -1.047881 | -2.06738E-01 | 2.53119E+00 | -3.76267E+00 | 1.89773E+00 |
| 6 | -1.996812 | -5.1228E-01 | 1.32543E+00 | -1.00378E+00 | 2.81005E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.445 | mm | 0.013 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.649646 | mm | 0.02 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 33.42 degrees as 2ω. It is taken as the half field.
- The focal length calculated from the table is 2.454 mm, the printed one 2.445 mm. The indices of
  the table seem to belong to another line of the spectrum than the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
