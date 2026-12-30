# Disc objective of two lenses, NA 0.80, 2.4732 mm, table 15

- lens: US6058095A/table-15
- source: US6058095A
- example: Twelfth Embodiment, Table 15 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4732
- numerical_aperture: 0.8
- wavelength_um: 0.68
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, an aspheric one and a small half ball with a flat
back. The numerical aperture is 0.80.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 680 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.9571.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.42115 | 2.6 | 1.493009 / 81.6 | FCD1, stop, asphere |
| 2 | -13.23414 | 0.94629 | air | asphere |
| 3 | 1.25 | 1.4 | 1.513615 / 64.1 | BK7 |
| 4 | infinity | 0.075 | air |  |
| 5 | infinity | 0.1 | 1.5769 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.346742 | -2.4483E-03 | -2.85636E-04 | -1.46599E-05 | -5.03982E-06 |
| 2 | 23.517622 | 3.19611E-03 | 2.60898E-04 | -1.04377E-04 | 2.64903E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4732 | mm | 0.0025 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 4.3923 | mm | 0.0044 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of glasses calls the second glass BACD5; the table and the text call it BK7, and the
  index is that of BK7.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.02 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
