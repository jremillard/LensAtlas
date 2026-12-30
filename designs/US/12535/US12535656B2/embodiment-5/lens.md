# Infrared projection lens of three plastic lenses, f/2.61

- lens: US12535656B2/embodiment-5
- source: US12535656B2
- example: Embodiment 5, tables 12 and 13 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.61
- half_field_deg: 36.8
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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.126 | air | stop |
| 2 | -9.775 | 1.003 | 1.6186 / 22.5 | element 1, asphere |
| 3 | -1.977 | 0.662 | air | asphere |
| 4 | -0.684 | 0.88 | 1.6186 / 22.5 | element 2, asphere |
| 5 | -1.031 | 0.033 | air | asphere |
| 6 | 3.553 | 1.469 | 1.6186 / 22.5 | element 3, asphere |
| 7 | -17.987 | 2.063 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -62.917 | 6.4279E-02 | -1.6275E+00 | 1.0685E+01 | -3.63E+01 | 6.2104E+01 | -4.4027E+01 |
| 3 | 1.6878 | 1.4099E-02 | -1.6561E-01 | 4.2693E-01 | -4.9321E-01 | 2.25E-01 | 1.217E-03 |
| 4 | -0.80481 | -4.375E-02 | -1.6544E-01 | 8.3181E-01 | -1.5902E+00 | 1.4444E+00 | -4.4742E-01 |
| 5 | -1.0305 | 9.021E-03 | -7.117E-02 | 1.12E-01 | -9.961E-02 | 4.2574E-02 | -6.46E-03 |
| 6 | -8.6108 | 4.0435E-02 | -1.306E-02 | 4.49E-04 | 8E-04 | -1.9E-04 | 1.23E-05 |
| 7 | 31.033 | -3.859E-02 | 3.5099E-02 | -1.786E-02 | 4.891E-03 | -6.9E-04 | 3.83E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 2.53 | mm | 0.015 | printed | Embodiment 5, tables 12 and 13 in text.md |
| image | distance of the image from the last surface | object at infinity | 2.063 | mm | 0.05 | printed | Embodiment 5, tables 12 and 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.643). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.6186
  for 1.643. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
