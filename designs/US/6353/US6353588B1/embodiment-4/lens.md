# Optical disc lens, 2 elements, 2.8283 mm, NA 0.9

- lens: US6353588B1/embodiment-4
- source: US6353588B1
- example: Embodiment 4 (Table 4) in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8283
- wavelength_um: 0.413
- reading: AI

## Description

An optical disc lens by Fuji Photo Optical Co., Ltd. from the patent "Objective lens used with high
density optical recording medium". It has 2 elements and 2 aspheric surfaces. The focal length is
2.8283 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 413 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 5.09.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0065 | 2.23 | 1.603351 / 61.9 | element 1, asphere |
| 2 | -20.3309 | 0.25 | air | asphere |
| 3 | 1.1285 | 1.03 | 1.527118 / 64.7 | element 2 |
| 4 | 0.8996 | 0.52 | air |  |
| 5 | infinity | 0.1 | 1.537978 / 55 | cover plate of the disc |
| 6 | infinity | 0.280287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 2.361717E-03 | 5.220805E-05 | -7.402689E-07 | -2.438281E-07 |
| 2 | -1 | 3.60441E-03 | -4.572956E-04 | 3.47361E-05 | -1.328485E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8283 | mm | 0.0113 | printed | Embodiment 4 (Table 4) in text.md |
| bf_lens | paraxial focus from surface 4 without the cover plate |  | 0.8654 | mm | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All indices are for 413 nm. With the printed beam diameter of 5.09 mm the numerical aperture is
  0.9.
- The patent also prints the focal length of the first lens, 4.503 mm; the table gives 4.5030 mm.
- The printed back focus of 0.8654 mm counts from the last lens surface (4) without the cover plate;
  it is compared here.
- The patent prints K = 0. It is written as K = -1 here (a parabola): with it all light meets within
  0.01 micrometer up to a numerical aperture of 0.8, with a sphere it does not focus at all. So the
  formula of the patent counts 1 for a sphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
