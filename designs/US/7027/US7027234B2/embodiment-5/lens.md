# Camera lens, 3 elements, 2.6 mm, f/2.8

- lens: US7027234B2/embodiment-5
- source: US7027234B2
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.8
- half_field_deg: 30.62
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Image-forming optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 2.6 mm at f/2.8, with a half field of 30.62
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
- Half field: 30.62 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.16 | air |  |
| 2 | infinity | 0.16 | air |  |
| 3 | -5288.01 | 1.07 | 1.583 / 59.1 | element 1, asphere |
| 4 | -0.95 | 0.493862 | air | asphere |
| 5 | -0.468 | 0.42 | 1.607 / 27.59 | element 2, asphere |
| 6 | -0.697 | 0.421569 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | element 3 |
| 8 | infinity | 1.233452 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1398380000 | -1.84276E-01 | -1.46215E-01 | -8.61596E-01 | 1.55364E+00 |
| 4 | -0.617306 | -1.65508E-02 | -8.14816E-02 | 1.69563E-01 | -9.93681E-02 |
| 5 | -0.80306 | 3.69603E-01 | 1.66349E+00 | -1.83815E+00 | 8.91812E-01 |
| 6 | -0.962718 | 5.32252E-02 | 5.03029E-01 | -2.5474E-01 | 2.09739E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.013 | printed | Embodiment 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.233452 | mm | 0.02 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 30.62 degrees as 2ω. It is taken as the half field.
- The focal length calculated from the table is 2.613 mm, the printed one 2.6 mm. The indices of the
  table seem to belong to another line of the spectrum than the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
