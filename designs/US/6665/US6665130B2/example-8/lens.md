# Objective for a blue-laser optical disc, two elements, f 1.58 mm, NA 0.95

- lens: US6665130B2/example-8
- source: US6665130B2
- example: Example 8 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.58
- magnification: -0.07
- numerical_aperture: 0.95
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: a plastic front lens and a glass lens; the
light source stands close. The disc is covered by a layer of only 0.01 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23.607 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.08.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.646 | 2.4 | 1.52469 / 56.5 | element 1, asphere |
| 2 | 12.904 | 0.1 | air | asphere |
| 3 | 0.839 | 1.1 | 1.59966 / 59.5 | element 2, asphere |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.01 | 1.61949 / 30 | protective layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.16256 | -1.4313E-02 | 5.0357E-03 | -5.7938E-03 | 1.2028E-03 | 4.7099E-05 | -1.1896E-04 | -8.2031E-05 | 6.6887E-05 | -1.5902E-05 |
| 2 | 0 | 5.1702E-02 | -1.1972E-02 | -1.7485E-02 | 6.9737E-03 | -8.6009E-03 | 3.712E-03 | 0 | 0 | 0 |
| 3 | -0.65244 | 1.8392E-01 | -2.0103E-01 | 7.1541E-01 | -6.115E-01 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 9 in text.md: the picture lies on the rear face of the protective layer |
| magnification | size of the image divided by the size of the object |  | -0.07 |  | 0.0051 | printed | Table 1 in text.md, printed without its sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.6256E-01 for the conic constant of surface 1. The minus sign is lost: with
  -0.16256 all rays up to the full aperture meet within 0.0002 mm, as printed they miss by 0.2 mm.
  All other examples have a negative constant there.
- Traced with real rays up to the numerical aperture of 0.95: they cross the axis within 0.2 um of
  the rear face of the protective layer. This proves the table.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 3.00
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
