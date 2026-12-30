# Infrared projection lens of three plastic lenses, f/2.08

- lens: US12535656B2/embodiment-1
- source: US12535656B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 2.08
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
| 1 | infinity | 0.12 | air | stop |
| 2 | -8.849 | 0.978 | 1.6186 / 22.5 | element 1, asphere |
| 3 | -2.012 | 0.653 | air | asphere |
| 4 | -0.682 | 0.888 | 1.6186 / 22.5 | element 2, asphere |
| 5 | -1.035 | 0.042 | air | asphere |
| 6 | 3.439 | 1.602 | 1.6186 / 22.5 | element 3, asphere |
| 7 | -20.159 | 2.054 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -250 | 5.9422E-02 | -1.6749E+00 | 1.0662E+01 | -3.6201E+01 | 6.2483E+01 | -4.2883E+01 |
| 3 | 1.7266 | 1.2908E-02 | -1.7616E-01 | 4.319E-01 | -4.8091E-01 | 2.3516E-01 | 1.2135E-02 |
| 4 | -0.80731 | -3.6435E-02 | -1.6382E-01 | 8.3822E-01 | -1.5848E+00 | 1.4484E+00 | -4.4527E-01 |
| 5 | -1.0586 | 1.1904E-02 | -7.0862E-02 | 1.1196E-01 | -9.969E-02 | 4.2519E-02 | -6.5074E-03 |
| 6 | -6.6014 | 3.9863E-02 | -1.3235E-02 | 4.6853E-04 | 8.0739E-04 | -1.8755E-04 | 1.2425E-05 |
| 7 | 29.578 | -3.929E-02 | 3.5114E-02 | -1.7851E-02 | 4.8945E-03 | -6.872E-04 | 3.8428E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 2.54 | mm | 0.015 | printed | Embodiment 1, tables 1 and 2 in text.md |
| image | distance of the image from the last surface | object at infinity | 2.054 | mm | 0.05 | printed | Embodiment 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.643). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.6186
  for 1.643. These indices are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
