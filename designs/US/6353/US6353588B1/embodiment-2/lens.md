# Optical disc lens, 2 elements, 2.7177 mm, NA 0.9

- lens: US6353588B1/embodiment-2
- source: US6353588B1
- example: Embodiment 2 (Table 2) in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7177
- wavelength_um: 0.413
- reading: AI

## Description

An optical disc lens by Fuji Photo Optical Co., Ltd. from the patent "Objective lens used with high
density optical recording medium". It has 2 elements and 2 aspheric surfaces. The focal length is
2.7177 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 413 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.89.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6586 | 2.3 | 1.603351 / 61.9 | element 1, asphere |
| 2 | -29.0491 | 0.03334 | air | asphere |
| 3 | 1.0944 | 1 | 1.527118 / 64.7 | element 2 |
| 4 | 0.8111 | 0.811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 3.590876E-03 | 8.604661E-05 | 5.038918E-07 | -1.439604E-06 |
| 2 | -1 | 4.883467E-03 | -1.069792E-03 | 1.095095E-04 | -4.841916E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7177 | mm | 0.0109 | printed | Embodiment 2 (Table 2) in text.md |
| bf | paraxial focus from the last surface |  | 0.811 | mm | 0.0015 | printed | Embodiment 2 (Table 2) in text.md |
| f_lens1 | focal length of the first lens, surfaces 1 and 2 |  | 4.1502 | mm | 0.004 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All indices are for 413 nm. With the printed beam diameter of 4.89 mm the numerical aperture is
  0.9.
- The patent prints K = 0. It is written as K = -1 here (a parabola): with it all light meets within
  0.01 micrometer up to a numerical aperture of 0.8, with a sphere it does not focus at all. So the
  formula of the patent counts 1 for a sphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
