# Aspheric lens without rings, f 100 mm, NA 0.20

- lens: US6545807B2/comparison-1
- source: US6545807B2
- example: Table 3 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- numerical_aperture: 0.2
- wavelength_um: 0.58756
- reading: AI

## Description

A lens that Pentax (Asahi Kogaku) gives for comparison: the same shape as the first embodiment, but
without the diffractive rings. Its spherical aberration changes strongly with the refractive index.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 587.56 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: numerical aperture 0.2.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.6 | 10 | 1.6000 | element 1, asphere |
| 2 | -2169.375 | 93.912 | air | to the image |

Materials are refractive indices at 587.56 nm.

| surface | K | A6 | A8 |
|---|---|---|---|
| 1 | -0.637332 | -7.44E-12 | -1.18E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 587.56 nm | 100 | mm | 0.4 | printed | Table 3 in text.md |
| bf | back focal distance | at 587.56 nm | 93.912 | mm | 0.1878 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
