# Camera lens, 3 elements, 2.681 mm, f/2.8

- lens: US7027234B2/embodiment-7
- source: US7027234B2
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.681
- f_number: 2.8
- half_field_deg: 31.19
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Image-forming optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 2.681 mm at f/2.8, with a half field of 31.19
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
- Half field: 31.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.161538 | air |  |
| 2 | infinity | 0.168242 | air |  |
| 3 | -7.376 | 1.03 | 1.525 / 56.2 | element 1, asphere |
| 4 | -0.847 | 0.553259 | air | asphere |
| 5 | -0.478 | 0.6 | 1.584 / 31 | element 2, asphere |
| 6 | -0.724 | 0.846112 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | element 3 |
| 8 | infinity | 1.07109 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.49247E-01 | 2.83331E-01 | -2.25748E+00 | 3.07337E+00 |
| 4 | -0.756301 | 3.85687E-02 | -7.90055E-02 | 1.1148E-01 | -8.25811E-02 |
| 5 | -0.869146 | 3.88165E-01 | 5.99971E-01 | -4.21568E-01 | 1.00493E-01 |
| 6 | -0.704793 | 9.02893E-02 | 2.2594E-01 | -5.59497E-02 | 1.51387E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.681 | mm | 0.013 | printed | Embodiment 7 in text.md |
| bf | paraxial focus from the last surface |  | 1.07109 | mm | 0.02 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 31.19 degrees as 2ω. It is taken as the half field.
- The focal length calculated from the table is 2.694 mm, the printed one 2.681 mm. The indices of
  the table seem to belong to another line of the spectrum than the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
