# Camera lens, 3 elements, 3.403 mm, f/2.8

- lens: US7027234B2/embodiment-4
- source: US7027234B2
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.403
- f_number: 2.8
- half_field_deg: 33.44
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Image-forming optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 3.403 mm at f/2.8, with a half field of 33.44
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
- Half field: 33.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air |  |
| 2 | infinity | 0.03 | air |  |
| 3 | 4.88 | 1.33 | 1.525 / 56.2 | element 1, asphere |
| 4 | -1.458 | 1.12 | air | asphere |
| 5 | -1 | 0.4 | 1.607 / 27.59 | element 2, asphere |
| 6 | -2.16 | 0.200014 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | element 3 |
| 8 | infinity | 0.749737 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.88002E-02 | -1.50985E-01 | 2.68742E-01 | -5.57846E-01 |
| 4 | -0.070376 | 1.02718E-02 | -2.01896E-01 | 2.09763E-01 | -9.76095E-02 |
| 5 | -2.346564 | -1.05585E+00 | 9.14878E-01 | -1.2044E-01 | -8.69787E-02 |
| 6 | 1.001121 | -3.28123E-01 | 2.14007E-01 | 2.42813E-02 | -2.04181E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.403 | mm | 0.12 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.749737 | mm | 0.02 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 33.44 degrees as 2ω. It is taken as the half field.
- The focal length calculated from the table is 3.516 mm, the printed one 3.403 mm. No single
  changed number explains the difference of 3 %. The printed total length agrees with the table. The
  numbers stand here as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
