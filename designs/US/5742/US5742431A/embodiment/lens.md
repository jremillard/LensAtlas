# Mirror telephoto lens for a single-use camera, 199 mm, f/6

- lens: US5742431A/embodiment
- source: US5742431A
- example: Table of the description, in text.md
- type: mirror camera lens
- elements: 1
- surfaces: sphere, even asphere, diffractive, mirror
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 199.4546
- f_number: 5.982443
- wavelength_um: 0.5461
- reading: AI

## Description

A telephoto lens by Kodak for a cheap camera. A curved part of the camera body is the main mirror. A
single plastic lens in front carries the second mirror, and a fine groove pattern on it removes the
color error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … + C10 r¹⁰ in mm at the
  design wavelength of 546.1 nm, first order. A negative C2 focuses. The patent numbers the terms
  DF1 to DF5.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 20.4441.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -370.344366 | 9 | 1.493778 | acrylic, outer ring |
| 2 | sphere | -412.006124 | 50 | air | diffractive outer ring; the light passes |
| 3 | conic | -250 | -50 | mirror | mirror on the front of the camera body |
| 4 | sphere | -412.006124 | 122.658 | mirror | inner part of the back of the lens |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 29.4933924 | -4.1039E-08 | -9.4617E-12 | -2.1873E-15 | -9.8471E-19 |
| 3 | 3.187421 | 0 | 0 | 0 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -4.5755e-06 | 6.4107e-09 | 3.0774e-12 | 1.1547e-15 | -1.3508e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 199.4546 | mm | 0.8 | printed | Table of the description, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the diffractive surface the focal length is 199.4546 mm, as printed. Without it, it is 199.82
  mm.
- The film stands 72.658 mm behind the main mirror, printed as D3. The last thickness is that plus
  the 50 mm from the second mirror back to the main mirror.
- Ray trace with the pattern: for the printed working F-number of 5.98 all rays on the axis meet the
  film within 0.012 mm of the middle.
- The text gives the clear radius of the lens as 35 mm. The pupil here follows from the printed
  working F-number.
- The light passes the outer ring of the lens and later meets the mirror in the middle of its back.
- The table was read by an AI from the text of the patent and traced before it was taken.
