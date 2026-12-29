# Projection television lens with a diffractive surface, F/1.29

- lens: US6529336B1/table-1
- source: US6529336B1
- example: table 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by U.S. Precision Lens. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. A flat
plastic plate with a diffractive surface takes away most of the color error. The table runs from the
screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.39 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 61.64.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d10 |
|---|---|---|---|---|
| 1 | 71.134 | 1.29 | 672.07 | 27.225 |
| 2 | 71.629 | 1.27 | 769.94 | 26.526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.6214 | 9 | 1.4938 / 57.2 | asphere |
| 2 | 55.9468 | 22.11697 | air | asphere |
| 3 | infinity | 0 | air | optional aperture against stray light |
| 4 | 63.9494 | 18 | 1.59142 / 61.0 |  |
| 5 | -134.1724 | 1 | air |  |
| 6 | 19996000 | 0.005 | 9999 / -3.4 | diffractive surface as a thin layer |
| 7 | infinity | 6 | 1.4938 / 57.2 | carrier of the diffractive surface |
| 8 | infinity | 9.48017 | air |  |
| 9 | -903.7057 | 8 | 1.4938 / 57.2 | asphere |
| 10 | -96.6566 | d10 | air | asphere |
| 11 | -40.3999 | 4 | 1.4938 / 57.2 | asphere |
| 12 | -42.6 | 9 | 1.432 / 50 | liquid |
| 13 | infinity | 14.1 | 1.562 / 50 | face plate of the tube |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2325E-06 | -7.5049E-10 | -2.713E-13 | -4.1105E-16 | 4.4689E-19 | -1.005E-22 |
| 2 | 0 | -2.1192E-07 | 3.0589E-11 | -1.9537E-13 | -1.3666E-15 | 1.4025E-18 | -3.2263E-22 |
| 9 | 0 | 9.1273E-07 | 1.9563E-09 | 2.4017E-12 | -2.9884E-15 | 1.2489E-18 | -1.2894E-22 |
| 10 | 0 | 2.3025E-06 | 3.1721E-09 | -6.1199E-12 | 1.9111E-14 | -2.0515E-17 | 7.834E-21 |
| 11 | 0 | -9.3441E-06 | 3.6121E-08 | -7.8947E-11 | 9.0452E-14 | -5.1506E-17 | 1.0853E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 71.134 | mm | 0.285 | printed | Table 1 in text.md |
| f_2 | focal length, position 2 | 2 | 71.629 | mm | 0.287 | printed | Table 1 in text.md |
| magnification_1 | magnification, position 1 | 1 | -0.1167 |  | 0.000467 | printed | Table 1 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.1013 |  | 0.000405 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the plastic ACRYLIC and the glass BACD5. The numbers used are 1.4938 / 57.2 (as in
  sister patents of this maker) and 1.59142 / 61.0 (catalog value of BaCD5 at the e line). They give
  the printed powers of all single lenses. The liquid and the face plate are printed as 432500 and
  562500, which means 1.432 / 50.0 and 1.562 / 50.0.
- The phosphor side of the tube is curved, with a radius of -350 mm. The rays end on this last
  surface.
- The diffractive surface is written the way of the patent: as a layer of 0.005 mm with the index
  9999 and the Abbe number -3.4 (Sweatt model). So a package needs no grating for it. Its front is
  printed as flat. Its real radius, 19,996 m, follows from the printed focal length of the
  diffractive surface, 2000.0 mm in Table 6: (9999 - 1) x 2000 mm. With it the lens has the printed
  focal length to the last digit.
- The radius of surface 13 is printed as "28" in the text, a misread sign for infinity. The printed
  power of the liquid lens fits a flat surface.
- Stop: the patent prints its place as 18.39 mm from surface 4. Counted from the surface in front of
  it, this is 0.39 mm behind surface 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
