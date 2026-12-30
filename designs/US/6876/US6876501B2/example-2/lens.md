# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 2

- lens: US6876501B2/example-2
- source: US6876501B2
- example: Example 2
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective for a blue-laser disc player, made of two lenses. It focuses parallel light through the
cover layer of the disc. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.726 | 1.797 | 1.52491/56.5 | asphere |
| 2 | 24.183 | 0.45 | air | asphere |
| 3 | 0.903 | 1.016 | 1.52491/56.5 |  |
| 4 | 3.044 | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61950/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.161673 | -7.88688E-03 | -1.90065E-03 | -4.61976E-04 | -1.91069E-04 | -4.57597E-05 | 1.80742E-05 | -1.24644E-05 |
| 2 | 303.022867 | 6.46329E-03 | -1.28072E-03 | -2.96976E-03 | 1.09133E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 2 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 2: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A8 of surface 2 as -0.00266976. With it the light does not come together: the
  path difference on the axis is many times larger. With -0.00296976 it is only 0.0029 waves, so the
  printed value is taken for a misprint (a 6 for a 9) and corrected here.
- The text of the patent has lost the columns of the coefficient table in places. The values were
  given to the surfaces where the light comes together, in agreement with other examples of the same
  objective where there are any.
- The table was read by an AI from the text of the patent and traced before it was taken.
