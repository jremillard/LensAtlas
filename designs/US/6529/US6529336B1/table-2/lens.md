# Projection television lens with a diffractive surface, F/1.27

- lens: US6529336B1/table-2
- source: US6529336B1
- example: table 2, in text.md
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
- Stop: 17.25 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 62.3.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d10 |
|---|---|---|---|---|
| 1 | 71.548 | 1.27 | 669.93 | 27.96 |
| 2 | 72.003 | 1.26 | 767.93 | 27.243 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.2124 | 6 | 1.4938 / 57.2 | asphere |
| 2 | 48.8057 | 26.68512 | air | asphere |
| 3 | 62.2295 | 18 | 1.59142 / 61.0 |  |
| 4 | -170.9164 | 1 | air |  |
| 5 | 19996000 | 0.005 | 9999 / -3.4 | diffractive surface as a thin layer |
| 6 | infinity | 6 | 1.4938 / 57.2 | carrier of the diffractive surface |
| 7 | infinity | 6.6 | air |  |
| 8 | infinity | 3.91941 | air | optional aperture against stray light |
| 9 | -1279.619 | 7 | 1.4938 / 57.2 | asphere |
| 10 | -94.3146 | d10 | air | asphere |
| 11 | -43.9745 | 4 | 1.4938 / 57.2 | asphere |
| 12 | -44 | 9 | 1.432 / 50 | liquid |
| 13 | infinity | 14.1 | 1.562 / 50 | face plate of the tube |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.362E-06 | -3.0451E-11 | -1.6856E-12 | -9.8743E-17 | 6.9042E-19 | -2.0047E-22 |
| 2 | 0 | -4.0532E-07 | 5.7926E-10 | -1.6747E-12 | -7.2393E-16 | 1.2554E-18 | -2.879E-22 |
| 9 | 0 | 1.4074E-06 | -6.4383E-10 | 8.5939E-12 | -8.576E-15 | 5.1244E-18 | -1.6711E-21 |
| 10 | 0 | 2.1954E-06 | 4.1546E-09 | -6.3741E-12 | 1.7081E-14 | -1.4451E-17 | 4.3058E-21 |
| 11 | 0 | -8.8062E-06 | 3.1881E-08 | -7.2816E-11 | 8.6836E-14 | -5.1853E-17 | 1.1727E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 71.548 | mm | 0.286 | printed | Table 2 in text.md |
| f_2 | focal length, position 2 | 2 | 72.003 | mm | 0.288 | printed | Table 2 in text.md |
| magnification_1 | magnification, position 1 | 1 | -0.1167 |  | 0.000467 | printed | Table 2 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.1013 |  | 0.000405 | printed | Table 2 in text.md |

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
- The first object distance is printed as -660.93. The printed overall length less the length of the
  lens is 800.20 - 130.27 = 669.93, and with 669.93 the magnification is the printed one. So 669.93
  is used.
- Stop: the patent prints its place as -0.75 mm from surface 4. Counted from the surface in front of
  it, this is 17.25 mm behind surface 3, inside the glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
