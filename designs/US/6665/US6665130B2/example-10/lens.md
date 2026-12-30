# Objective for a blue-laser optical disc, two elements, f 1.7 mm, NA 0.88

- lens: US6665130B2/example-10
- source: US6665130B2
- example: Example 10 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7
- numerical_aperture: 0.88
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: both lenses of light plastic. The disc is
covered by a layer of only 0.08 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.903 | 2.25 | 1.52469 / 56.5 | element 1, asphere |
| 2 | 7.424 | 0.1 | air | asphere |
| 3 | 0.847 | 1.1 | 1.52469 / 56.5 | element 2, asphere |
| 4 | infinity | 0.2 | air |  |
| 5 | infinity | 0.08 | 1.61949 / 30 | protective layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.18109 | -5.5343E-03 | 2.2942E-03 | -2.3154E-03 | 8.1648E-05 | 8.3104E-05 | 1.398E-04 | -1.1465E-04 | 2.3944E-05 | -1.8213E-06 |
| 2 | 0 | 2.2669E-02 | -1.8405E-02 | 2.1686E-02 | -2.6401E-02 | 7.068E-03 | 1.0319E-03 | 1.9063E-09 | 0 | 0 |
| 3 | -1.114 | 2.3507E-01 | -5.9171E-02 | 4.099E-01 | -2.4473E-01 | 1.7123E-11 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 11 in text.md: the picture lies on the rear face of the protective layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.0319E-02 for A14 of surface 2. It is 1.0319E-03, as in example 1: with it all
  rays up to the full aperture meet within 0.0002 mm, as printed the outer rays miss by 0.1 mm.
- Traced with real rays up to the numerical aperture of 0.88: they cross the axis within 0.2 um of
  the rear face of the protective layer. This proves the table.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 2.99
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
