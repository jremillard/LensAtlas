# Camera lens, 4 elements, 2.358 mm, f/2.8

- lens: US7027234B2/embodiment-6
- source: US7027234B2
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.358
- f_number: 2.8
- half_field_deg: 29.62
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Image-forming optical system". It has 4
elements and 4 aspheric surfaces. The focal length is 2.358 mm at f/2.8, with a half field of 29.62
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
- Half field: 29.62 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.16 | air |  |
| 2 | infinity | 0.16 | air |  |
| 3 | 11.81 | 1.04 | 1.525 / 56.2 | element 1, asphere |
| 4 | -0.876 | 0.637961 | air | asphere |
| 5 | -0.423 | 0.45 | 1.607 / 27.59 | element 2, asphere |
| 6 | -0.616 | 0.270362 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | element 3 |
| 8 | infinity | 0.4 | air |  |
| 9 | infinity | 0.4 | 1.517 / 64.2 | element 4 |
| 10 | infinity | 0.184347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.25175E-01 | -3.19327E-01 | -9.15425E-01 | -6.00012E-01 |
| 4 | -0.062686 | 6.09215E-02 | -7.55352E-02 | 2.90687E-02 | 1.90899E-01 |
| 5 | -0.872817 | -1.69716E-01 | 1.99671E+00 | -1.23634E+00 | 1.2567E-01 |
| 6 | -0.855823 | -2.79271E-02 | 3.40077E-01 | 1.96164E-01 | -1.87546E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.358 | mm | 0.013 | printed | Embodiment 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.184347 | mm | 0.02 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A10 of surface 4 is printed as -0.190899. With this sign oblique light is blurred by up
  to 0.14 mm. With +0.190899 the picture is sharp to 0.006 mm over the whole field. No other single
  change does this. It is corrected here.
- The patent prints 29.62 degrees as 2ω. It is taken as the half field.
- The focal length calculated from the table is 2.368 mm, the printed one 2.358 mm. The indices of
  the table seem to belong to another line of the spectrum than the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
