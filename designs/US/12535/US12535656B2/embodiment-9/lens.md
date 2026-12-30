# Infrared projection lens of three plastic lenses, f/1.74

- lens: US12535656B2/embodiment-9
- source: US12535656B2
- example: Embodiment 9, tables 24 and 25 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.13
- f_number: 1.74
- half_field_deg: 40.5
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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | -3.741 | 0.5 | 1.6186 / 22.5 | element 1, asphere |
| 3 | -0.77 | 0.336 | air | asphere |
| 4 | -0.428 | 0.55 | 1.6186 / 22.5 | element 2, asphere |
| 5 | -0.531 | 0.03 | air | asphere |
| 6 | 4.577 | 0.682 | 1.6186 / 22.5 | element 3, asphere |
| 7 | -3.808 | 0.714 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -271.57 | 3.8647E-01 | -5.3816E+01 | 1.2103E+03 | -1.5206E+04 | 9.8941E+04 | -2.6148E+05 |
| 3 | 0.79206 | 4.1079E-01 | -6.9747E+00 | 6.3692E+01 | -1.9813E+02 | 1.2478E+01 | 6.4976E+02 |
| 4 | -0.62303 | -1.2893E+00 | 9.0844E-01 | 1.0998E+02 | -7.7747E+02 | 2.2503E+03 | -2.5298E+03 |
| 5 | -1.2592 | -1.9781E-01 | -2.1376E+00 | 1.5038E+01 | -4.3836E+01 | 6.0617E+01 | -3.2932E+01 |
| 6 | -500.02 | 5.8242E-01 | -5.3947E-01 | -2.236E-01 | 4.9685E-01 | 4.0492E-02 | -1.62E-01 |
| 7 | 5.9234 | 5.9071E-03 | 6.4507E-01 | -2.0498E+00 | 2.3596E+00 | -1.0034E+00 | 7.8511E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.13 | mm | 0.0068 | printed | Embodiment 9, tables 24 and 25 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.714 | mm | 0.05 | printed | Embodiment 9, tables 24 and 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.643). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.6186
  for 1.643. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
