# Camera lens, 3 elements, 3.385 mm, f/2.8

- lens: US7027234B2/embodiment-3
- source: US7027234B2
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.385
- f_number: 2.8
- half_field_deg: 33.93
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Image-forming optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 3.385 mm at f/2.8, with a half field of 33.93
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
- Half field: 33.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air |  |
| 2 | infinity | 0.03 | air |  |
| 3 | 6.513 | 1.45 | 1.525 / 56.2 | element 1, asphere |
| 4 | -1.259 | 0.923303 | air | asphere |
| 5 | -0.705 | 0.69 | 1.607 / 27.59 | element 2, asphere |
| 6 | -1.138 | 0.200014 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | element 3 |
| 8 | infinity | 1.044995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.20969E-02 | -6.14064E-02 | 1.18056E-01 | -7.04346E-01 |
| 4 | -0.252467 | 8.38535E-03 | -1.18175E-01 | 1.31749E-01 | -7.25158E-02 |
| 5 | -3.095642 | -8.496E-01 | 8.25137E-01 | -2.94824E-01 | 1.11783E-02 |
| 6 | -3.231028 | -1.97228E-01 | 7.19297E-02 | 3.20525E-02 | -1.35981E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.385 | mm | 0.013 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.044995 | mm | 0.02 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 33.93 degrees as 2ω. It is taken as the half field.
- The focal length calculated from the table is 3.394 mm, the printed one 3.385 mm. The indices of
  the table seem to belong to another line of the spectrum than the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
