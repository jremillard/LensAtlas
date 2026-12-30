# Infrared projection lens of three plastic lenses, f/1.28

- lens: US12535656B2/embodiment-7
- source: US12535656B2
- example: Embodiment 7, tables 18 and 19 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.97
- f_number: 1.28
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
| 1 | infinity | 0.07 | air | stop |
| 2 | -9.015 | 0.425 | 1.6186 / 22.5 | element 1, asphere |
| 3 | -0.797 | 0.294 | air | asphere |
| 4 | -0.304 | 0.329 | 1.6186 / 22.5 | element 2, asphere |
| 5 | -0.474 | 0.033 | air | asphere |
| 6 | 1.31 | 0.761 | 1.6186 / 22.5 | element 3, asphere |
| 7 | -1.866 | 0.54 | air | to the image, asphere |

Materials are index / Abbe number: the index at 940 nm (calculated, see Notes) and the printed Abbe
number at the d line.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 104.28 | 2.8405E+00 | -8.2218E+01 | 5.3431E+02 | 1.1837E+04 | -2.9496E+05 | 2.8558E+06 | -1.4486E+07 | 3.7736E+07 |
| 3 | 0.40339 | -1.0632E+00 | 5.609E+01 | -1.1171E+03 | 1.1144E+04 | -6.4635E+04 | 2.2716E+05 | -4.7813E+05 | 5.5765E+05 |
| 4 | -0.94205 | 4.307E-01 | -1.6601E+01 | 3.3258E+02 | -2.8349E+03 | 1.3639E+04 | -3.945E+04 | 6.7014E+04 | -6.0578E+04 |
| 5 | -1.0318 | -9.2765E-02 | -5.055E+00 | 7.7527E+01 | -4.4271E+02 | 1.3674E+03 | -2.5131E+03 | 2.7394E+03 | -1.6418E+03 |
| 6 | -6.3598 | -2.2142E-01 | 2.5959E+00 | -8.5412E+00 | 1.4973E+01 | -1.586E+01 | 1.0169E+01 | -4.0873E+00 | 9.7767E-01 |
| 7 | -74.672 | -1.2979E+00 | 6.6216E+00 | -2.0474E+01 | 4.4941E+01 | -6.9219E+01 | 7.0343E+01 | -4.4432E+01 | 1.5736E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 0.97 | mm | 0.0058 | printed | Embodiment 7, tables 18 and 19 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.54 | mm | 0.05 | printed | Embodiment 7, tables 18 and 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 940 nm as the wavelength but prints the indices at the d line (1.643). The
  printed focal lengths of the single lenses do not fit these; over all embodiments they give 1.6186
  for 1.643. These indices are used here.
- The last line of the aspheric table is printed A20, right after A16. It is taken as A18: the spot
  on the axis is then 0.011 mm, with A20 it is 0.075 mm. The outermost rays of the full f/1.28 beam
  still fail in both cases.
- The table was read by an AI from the text of the patent and traced before it was taken.
