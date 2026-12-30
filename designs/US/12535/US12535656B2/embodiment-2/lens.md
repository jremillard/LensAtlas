# Infrared projection lens of three plastic lenses, f/2.08

- lens: US12535656B2/embodiment-2
- source: US12535656B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.55
- f_number: 2.08
- half_field_deg: 36.55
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
- Half field: 36.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.129 | air | stop |
| 2 | -7.232 | 1.012 | 1.5345 / 56 | element 1, asphere |
| 3 | -1.491 | 0.572 | air | asphere |
| 4 | -0.621 | 0.949 | 1.5345 / 56 | element 2, asphere |
| 5 | -0.998 | 0.041 | air | asphere |
| 6 | 2.999 | 1.797 | 1.5345 / 56 | element 3, asphere |
| 7 | -18.676 | 1.829 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -36.754 | 4.2437E-02 | -1.5496E+00 | 1.0377E+01 | -3.6217E+01 | 6.283E+01 | -4.2699E+01 |
| 3 | 0.90959 | 3.0633E-02 | -1.492E-01 | 4.4256E-01 | -4.7628E-01 | 2.4742E-01 | 4.0845E-02 |
| 4 | -0.85075 | -9.4484E-03 | -1.555E-01 | 8.53E-01 | -1.5511E+00 | 1.4631E+00 | -4.7883E-01 |
| 5 | -1.0284 | 1.2979E-02 | -7.0157E-02 | 1.1374E-01 | -9.9187E-02 | 4.2397E-02 | -6.6439E-03 |
| 6 | -6.3168 | 3.9146E-02 | -1.3213E-02 | 5.9197E-04 | 8.2005E-04 | -1.9361E-04 | 1.3332E-05 |
| 7 | 55.82 | -4.1378E-02 | 3.503E-02 | -1.7805E-02 | 4.9129E-03 | -6.802E-04 | 3.7468E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 2.55 | mm | 0.015 | printed | Embodiment 2, tables 3 and 4 in text.md |
| image | distance of the image from the last surface | object at infinity | 1.829 | mm | 0.05 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.544). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.5345
  for 1.544. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
