# Optical disc lens, 2 elements, 2.4587 mm, NA 0.9

- lens: US6353588B1/embodiment-3
- source: US6353588B1
- example: Embodiment 3 (Table 3) in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4587
- wavelength_um: 0.413
- reading: AI

## Description

An optical disc lens by Fuji Photo Optical Co., Ltd. from the patent "Objective lens used with high
density optical recording medium". It has 2 elements and 2 aspheric surfaces. The focal length is
2.4587 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 413 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.43.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6586 | 2.3 | 1.603351 / 61.9 | element 1, asphere |
| 2 | -29.0491 | 0.03084 | air | asphere |
| 3 | 1.0299 | 1 | 1.687961 / 57 | element 2 |
| 4 | 0.64 | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 3.590876E-03 | 8.604661E-05 | 5.038918E-07 | -1.439604E-06 |
| 2 | -1 | 4.883467E-03 | -1.069792E-03 | 1.095095E-04 | -4.841916E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4587 | mm | 0.00983 | printed | Embodiment 3 (Table 3) in text.md |
| bf | paraxial focus from the last surface |  | 0.64 | mm | 0.0015 | printed | Embodiment 3 (Table 3) in text.md |
| f_lens1 | focal length of the first lens, surfaces 1 and 2 |  | 4.1502 | mm | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All indices are for 413 nm. With the printed beam diameter of 4.43 mm the numerical aperture is
  0.9.
- The coefficient A_6 of surface 2 is printed as -0.069792 x 10^-2. It is taken as -0.1069792 x
  10^-2: the patent says that the first lens is the same as in Embodiment 1.
- The patent prints K = 0. It is written as K = -1 here (a parabola): with it all light meets within
  0.01 micrometer up to a numerical aperture of 0.8, with a sphere it does not focus at all. So the
  formula of the patent counts 1 for a sphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
