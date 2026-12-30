# DVD objective, 1 element, 3.05 mm, NA 0.65

- lens: US6490100B1/example-1
- source: US6490100B1
- example: Specific numerical example in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- numerical_aperture: 0.65
- wavelength_um: 0.65
- reading: AI

## Description

A single glass or plastic lens for writing and reading DVDs, from the patent "Optical head
apparatus, optical information recording and reproducing apparatus". Both faces are aspheric. It is
made so that a small tilt of the lens can cancel the blur (coma) of a tilted disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.965.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.003 | 1.692 | 1.60297 | element 1, asphere |
| 2 | -15.33015 | 1.70111 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 4 | infinity | 0 | air | recorded layer |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6765663 | 2.527642E-03 | 1.525075E-04 | -2.502308E-05 | -6.699123E-06 |
| 2 | -67.07921 | 5.385577E-03 | -1.818641E-03 | 2.990897E-04 | -2.064762E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | Numerical example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints neither the distance to the disc nor the index of the disc. 1.58, the value of
  polycarbonate, is used, and the distance is the paraxial focus.
- Real rays up to NA 0.65 meet within 0.0002 mm, as the printed error of 3.4 thousandths of a
  wavelength demands. This proves signs and powers of ten of all terms.
- The wavelength is not printed beside the table. 0.65 µm is used, the usual one for DVD.
- The table was read by an AI from the text of the patent and traced before it was taken.
