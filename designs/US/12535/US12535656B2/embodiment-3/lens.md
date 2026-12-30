# Infrared projection lens of three plastic lenses, f/2.08

- lens: US12535656B2/embodiment-3
- source: US12535656B2
- example: Embodiment 3, tables 6 and 7 in text.md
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
| 2 | -7.033 | 1.025 | 1.5257 / 56 | element 1, asphere |
| 3 | -1.429 | 0.564 | air | asphere |
| 4 | -0.611 | 0.954 | 1.5257 / 56 | element 2, asphere |
| 5 | -0.996 | 0.041 | air | asphere |
| 6 | 2.913 | 1.815 | 1.5257 / 56 | element 3, asphere |
| 7 | -18.867 | 1.793 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -16.858 | 4.3414E-02 | -1.5241E+00 | 1.0316E+01 | -3.6201E+01 | 6.2641E+01 | -4.2202E+01 |
| 3 | 0.7535 | 3.4694E-02 | -1.472E-01 | 4.4315E-01 | -4.8058E-01 | 2.4363E-01 | 4.9871E-02 |
| 4 | -0.85909 | 4.2785E-03 | -1.6306E-01 | 8.4942E-01 | -1.5491E+00 | 1.4671E+00 | -4.8101E-01 |
| 5 | -1.027 | 1.2799E-02 | -6.9857E-02 | 1.1359E-01 | -9.9126E-02 | 4.237E-02 | -6.6362E-03 |
| 6 | -6.5932 | 3.9003E-02 | -1.3108E-02 | 6.2268E-04 | 8.1689E-04 | -1.9579E-04 | 1.3778E-05 |
| 7 | 54.783 | -4.2086E-02 | 3.5109E-02 | -1.7791E-02 | 4.9103E-03 | -6.8077E-04 | 3.7752E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 2.55 | mm | 0.015 | printed | Embodiment 3, tables 6 and 7 in text.md |
| image | distance of the image from the last surface | object at infinity | 1.793 | mm | 0.05 | printed | Embodiment 3, tables 6 and 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.535). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.5257
  for 1.535. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
