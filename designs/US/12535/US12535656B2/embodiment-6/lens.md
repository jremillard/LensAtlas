# Infrared projection lens of three plastic lenses, f/1.83

- lens: US12535656B2/embodiment-6
- source: US12535656B2
- example: Embodiment 6, tables 15 and 16 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.14
- f_number: 1.83
- half_field_deg: 38.0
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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.111 | air | stop |
| 2 | -1.471 | 0.474 | 1.6186 / 22.5 | element 1, asphere |
| 3 | -0.565 | 0.293 | air | asphere |
| 4 | -0.28 | 0.308 | 1.6186 / 22.5 | element 2, asphere |
| 5 | -0.427 | 0.032 | air | asphere |
| 6 | 2.404 | 1.063 | 1.6186 / 22.5 | element 3, asphere |
| 7 | -2.597 | 0.715 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0606 | 2.4381E-01 | -4.4288E+01 | 9.2107E+02 | -1.1087E+04 | 6.7598E+04 | -1.8906E+05 | 1.8712E+05 |
| 3 | -0.14113 | 6.5441E-01 | -5.4653E+00 | 2.5031E+01 | -5.4529E+01 | 1.5006E+02 | -1.0416E+03 | 2.8519E+03 |
| 4 | -0.80249 | 1.7799E+00 | -1.0137E+01 | 1.0454E+02 | -4.9548E+02 | 1.3701E+03 | -2.3129E+03 | 2.5689E+03 |
| 5 | -1.1312 | 1.2642E-01 | -2.091E+00 | 1.0891E+01 | -3.2261E+01 | 4.4222E+01 | -2.4144E+01 | 3.2783E+00 |
| 6 | -12.935 | 2.5109E-01 | -3.1549E-01 | 5.1997E-02 | 2.5555E-01 | -1.9441E-01 | 4.4594E-02 | -1.4533E-03 |
| 7 | 1.8657 | -2.581E-01 | 1.0357E+00 | -1.7543E+00 | 1.5195E+00 | -6.8059E-01 | 1.9464E-01 | -4.0306E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.14 | mm | 0.0068 | printed | Embodiment 6, tables 15 and 16 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.715 | mm | 0.05 | printed | Embodiment 6, tables 15 and 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.643). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.6186
  for 1.643. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
