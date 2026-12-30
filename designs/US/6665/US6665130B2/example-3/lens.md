# Objective for a blue-laser optical disc, two elements, f 1.67 mm, NA 0.9

- lens: US6665130B2/example-3
- source: US6665130B2
- example: Example 3 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.67
- magnification: -0.08
- numerical_aperture: 0.9
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: both lenses of light plastic; the light
source stands close, so no collimating lens is needed. The disc is covered by a layer of only 0.05
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20.586 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.09.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.808 | 2.23 | 1.52469 / 56.5 | element 1, asphere |
| 2 | 31.596 | 0.1 | air | asphere |
| 3 | 0.899 | 1.2 | 1.52469 / 56.5 | element 2, asphere |
| 4 | infinity | 0.23 | air |  |
| 5 | infinity | 0.05 | 1.61949 / 30 | protective layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.25248 | -1.2639E-02 | 3.6379E-03 | -2.0286E-03 | -1.5845E-04 | 3.9756E-05 | 1.775E-04 | -1.0393E-04 | 1.6364E-05 | -1.2742E-06 |
| 2 | 0 | 2.5943E-03 | 1.1603E-02 | 7.5608E-03 | -1.7539E-02 | 5.0953E-03 | 0 | 0 | 0 | 0 |
| 3 | -1.2216 | 2.2069E-01 | -6.9836E-02 | 2.8821E-01 | -1.4953E-01 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 4 in text.md: the picture lies on the rear face of the protective layer |
| magnification | size of the image divided by the size of the object |  | -0.08 |  | 0.0051 | printed | Table 1 in text.md, printed without its sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with real rays up to the numerical aperture of 0.9: they cross the axis within 1.5 um of
  the rear face of the protective layer. This proves the table.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 3.01
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
