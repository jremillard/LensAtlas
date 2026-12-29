# Projection television lens without diffractive surface, for comparison, F/1.29

- lens: US6529336B1/table-3
- source: US6529336B1
- example: table 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by U.S. Precision Lens. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. It is the
comparison for the two lenses with a diffractive surface and has the same build without it. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.61 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 61.9.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 |
|---|---|---|---|---|
| 1 | 71.364 | 1.29 | 671.98 | 27.305 |
| 2 | 71.857 | 1.25 | 770.12 | 26.612 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.8412 | 9 | 1.4938 / 57.2 | asphere |
| 2 | 53.6487 | 23.92789 | air | asphere |
| 3 | infinity | 0 | air | plane without a lens |
| 4 | 62.337 | 18 | 1.59142 / 61.0 |  |
| 5 | -151.5454 | 8 | air |  |
| 6 | infinity | 5.7117 | air |  |
| 7 | 1639.1639 | 9 | 1.4938 / 57.2 | asphere |
| 8 | -97.1935 | d8 | air | asphere |
| 9 | -40.3999 | 4 | 1.4938 / 57.2 | asphere |
| 10 | -42.6 | 9 | 1.432 / 50 | liquid |
| 11 | infinity | 14.1 | 1.562 / 50 | face plate of the tube |
| 12 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.3461E-07 | -5.673E-10 | -4.5333E-13 | -4.3712E-16 | 4.7297E-19 | -1.0474E-22 |
| 2 | 0 | 4.0601E-07 | -2.8649E-10 | 2.6176E-14 | -1.3875E-15 | 1.2042E-18 | -2.3346E-22 |
| 7 | 0 | 6.6165E-07 | 9.2944E-10 | 3.2892E-12 | -3.1069E-15 | 1.2133E-18 | -1.0162E-23 |
| 8 | 0 | 1.8506E-06 | 2.9676E-09 | -6.7252E-12 | 1.9458E-14 | -1.9846E-17 | 7.6258E-21 |
| 9 | 0 | -9.3441E-06 | 3.6121E-08 | -7.8947E-11 | 9.0452E-14 | -5.1506E-17 | 1.0853E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 71.364 | mm | 0.285 | printed | Table 3 in text.md |
| f_2 | focal length, position 2 | 2 | 71.857 | mm | 0.287 | printed | Table 3 in text.md |
| magnification_1 | magnification, position 1 | 1 | -0.1167 |  | 0.000467 | printed | Table 3 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.1013 |  | 0.000405 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the plastic ACRYLIC and the glass BACD5. The numbers used are 1.4938 / 57.2 (as in
  sister patents of this maker) and 1.59142 / 61.0 (catalog value of BaCD5 at the e line). They give
  the printed powers of all single lenses. The liquid and the face plate are printed as 432500 and
  562500, which means 1.432 / 50.0 and 1.562 / 50.0.
- The phosphor side of the tube is curved, with a radius of -350 mm. The rays end on this last
  surface.
- Two asphere terms begin with a 0 in the text, unlike all others: A4 of surface 9 (-0.3441e-06) and
  A6 of surface 7 (0.2944e-10). They are read as -9.3441e-06, as in Table 1 for the same lens, and
  9.2944e-10. The rays of the full aperture then meet much closer (within 0.3 mm in place of 2 mm).
- Stop: the patent prints its place as 18.61 mm from surface 4. Counted from the surface in front of
  it, this is 0.61 mm behind surface 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
