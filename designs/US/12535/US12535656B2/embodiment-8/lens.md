# Infrared projection lens of three plastic lenses, f/2.11

- lens: US12535656B2/embodiment-8
- source: US12535656B2
- example: Embodiment 8, tables 21 and 22 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: 2.11
- half_field_deg: 39.3
- wavelength_um: 0.94
- reading: AI

## Description

Tiny lens that projects a pattern of laser spots or lines of infrared light. Three aspheric plastic
lenses. By ?, from the patent "Infrared projection lens assembly and infrared projection module".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm, calculated from the printed focal lengths of the lenses. The Abbe
  number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -1.544 | 0.447 | 1.6186 / 22.5 | element 1, asphere |
| 3 | -0.681 | 0.478 | air | asphere |
| 4 | -0.519 | 0.401 | 1.6186 / 22.5 | element 2, asphere |
| 5 | -0.649 | 0.035 | air | asphere |
| 6 | 6.028 | 0.794 | 1.6186 / 22.5 | element 3, asphere |
| 7 | -1.953 | 0.743 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -12.882 | 9.4076E-02 | -4.4931E+01 | 8.8443E+02 | -1.1009E+04 | 7.251E+04 | -1.9095E+05 |
| 3 | 0.63574 | 3.9398E-01 | -3.3618E+00 | 3.3334E+01 | -1.6767E+02 | 2.2446E+02 | 8.9764E+02 |
| 4 | -0.63032 | -1.1936E+00 | -7.2354E+00 | 7.2604E+01 | -4.9093E+02 | 1.6241E+03 | -1.7848E+03 |
| 5 | -0.79835 | -2.3674E-01 | -1.2366E+00 | 8.7894E+00 | -3.1535E+01 | 4.8237E+01 | -2.517E+01 |
| 6 | 12.824 | 3.389E-01 | -2.9319E-01 | 4.5279E-02 | 2.3967E-01 | -2.0516E-01 | 4.5873E-02 |
| 7 | -29.15 | -2.734E-01 | 9.1826E-01 | -1.5009E+00 | 1.5116E+00 | -7.8095E-01 | 1.4602E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.28 | mm | 0.0077 | printed | Embodiment 8, tables 21 and 22 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.743 | mm | 0.05 | printed | Embodiment 8, tables 21 and 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.643). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.6186
  for 1.643. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
