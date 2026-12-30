# Disc objective of two lenses, NA 0.80, 2.3684 mm, table 14

- lens: US6058095A/table-14
- source: US6058095A
- example: Eleventh Embodiment, Table 14 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3684
- numerical_aperture: 0.8
- wavelength_um: 0.635
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, an aspheric one and a small half ball with a flat
back. The numerical aperture is 0.80.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.7894.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.46917 | 3.042666 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | -12.58525 | 0.491772 | air | asphere |
| 3 | 1.25 | 1.481326 | 1.515014 | BK7 |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc and for BK7.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.177274 | -3.53215E-03 | -4.52433E-04 | -5.5616E-06 | -9.91159E-06 | -1.28023E-08 | -1.59371E-07 |
| 2 | -13.032252 | 3.07368E-03 | 7.99138E-05 | 2.42782E-04 | -9.81829E-05 | -3.24027E-05 | 1.62258E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3684 | mm | 0.0024 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 4.4767 | mm | 0.0045 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space between the lens and the disc is printed as 0.30 and taken as 0.1.
  All other numbers are those of table 3, where 0.1 is printed; with 0.30 the focus is 0.2 mm in
  front of the printed plane.
- The list of glasses calls the second glass BACD5; the table and the text call it BK7, and the
  index is that of BK7.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.13 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
