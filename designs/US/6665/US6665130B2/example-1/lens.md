# Objective for a blue-laser optical disc, two elements, f 1.67 mm, NA 0.9

- lens: US6665130B2/example-1
- source: US6665130B2
- example: Example 1 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- numerical_aperture: 0.9
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: both lenses of light plastic. The disc is
covered by a layer of only 0.05 mm.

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
| 1 | 1.755 | 2.15 | 1.52469 / 56.5 | element 1, asphere |
| 2 | 5.627 | 0.1 | air | asphere |
| 3 | 0.819 | 1.1 | 1.52469 / 56.5 | element 2, asphere |
| 4 | infinity | 0.17 | air |  |
| 5 | infinity | 0.05 | 1.61949 / 30 | protective layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.17463 | -5.0345E-03 | 2.0602E-03 | -2.0117E-03 | -2.9425E-04 | 5.7128E-05 | 2.0154E-04 | -1.0445E-04 | 8.8905E-06 | 1.1041E-07 |
| 2 | 0 | 3.1674E-02 | -6.9427E-04 | -1.3117E-03 | -2.0399E-02 | 7.4246E-03 | 1.0319E-03 | 1.8876E-09 | 0 | 0 |
| 3 | -1.0379 | 2.4662E-01 | -1.2226E-01 | 7.1215E-01 | -4.9112E-01 | 1.7296E-11 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 2 in text.md: the picture lies on the rear face of the protective layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with real rays up to the numerical aperture of 0.9: they cross the axis within 0.3 um of
  the rear face of the protective layer. This proves the table.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 3.01
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
