# Infrared projection lens of three plastic lenses, f/2.07

- lens: US12535656B2/embodiment-4
- source: US12535656B2
- example: Embodiment 4, tables 9 and 10 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.07
- half_field_deg: 36.7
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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.252 | air | stop |
| 2 | -3.22 | 0.553 | 1.6186 / 22.5 | element 1, asphere |
| 3 | -1.567 | 0.604 | air | asphere |
| 4 | -0.7 | 0.941 | 1.6186 / 22.5 | element 2, asphere |
| 5 | -1.075 | 0.043 | air | asphere |
| 6 | 4.083 | 1.525 | 1.6186 / 22.5 | element 3, asphere |
| 7 | -9.406 | 2.42 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -51.445 | -5.5663E-02 | -1.841E+00 | 1.1465E+01 | -3.606E+01 | 5.7461E+01 | -3.6331E+01 |
| 3 | 1.3587 | 5.4374E-02 | -1.8885E-01 | 4.1856E-01 | -3.7825E-01 | 3.1367E-01 | -2.8695E-02 |
| 4 | -0.87136 | 2.2623E-02 | -2.2477E-01 | 7.6076E-01 | -1.5153E+00 | 1.543E+00 | -5.2939E-01 |
| 5 | -1.2023 | 1.6711E-02 | -8.0653E-02 | 1.137E-01 | -9.9076E-02 | 4.139E-02 | -6.3165E-03 |
| 6 | -12.503 | 3.7027E-02 | -1.323E-02 | 5.5997E-04 | 8.2735E-04 | -1.8717E-04 | 1.1111E-05 |
| 7 | 14.67 | -4.2335E-02 | 3.5871E-02 | -1.7626E-02 | 4.8989E-03 | -6.9824E-04 | 3.9674E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 2.53 | mm | 0.015 | printed | Embodiment 4, tables 9 and 10 in text.md |
| image | distance of the image from the last surface | object at infinity | 2.42 | mm | 0.05 | printed | Embodiment 4, tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.643). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.6186
  for 1.643. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
