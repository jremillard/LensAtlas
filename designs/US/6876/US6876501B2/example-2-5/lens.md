# Blue-laser disc objective, NA 0.85, f = 1.765 mm, example 2-5

- lens: US6876501B2/example-2-5
- source: US6876501B2
- example: Example 2-5
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective for a blue-laser disc player, made of two lenses. It focuses parallel light through the
cover layer of the disc. Fine ring-shaped grooves on two faces correct the color error when the
laser changes its wavelength. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.405 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 1, the diaphragm touches it.
- Aperture: numerical aperture 0.85.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.118 | 2.3 | 1.52491/56.5 | diffractive, asphere |
| 2 | 5.289 | 0.1 | air | asphere |
| 3 | 0.906 | 1.1 | 1.52491/56.5 | diffractive, asphere |
| 4 | infinity | 0.218 | air |  |
| 5 | infinity | 0.1 | 1.61949/30.0 | cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.057076 | -2.8402E-03 | 1.3466E-03 | -2.0147E-03 | 2.1181E-04 | 8.3926E-06 | 8.5515E-05 | -3.5052E-05 |
| 2 | 20.732 | 1.3016E-02 | -3.141E-02 | -2.2514E-02 | 4.8879E-02 | -3.3164E-02 | 0 | 0 |
| 3 | -0.6909 | 1.333E-01 | -5.2403E-02 | 3.0541E-01 | -1.7753E-01 | 0 | 0 | 0 |

| surface | C2 |
|---|---|
| 1 | -1.2273E-02 |
| 3 | -2.1099E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table 46 |
| image | paraxial image distance | in the disc | 0.1 | mm | 0.005 | printed | table 51: thickness of the cover layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A6 of surface 3 as -0.0052403. With it the light does not come together: the path
  difference on the axis is many times larger. With -0.052403 it is only 0.031 waves, so the printed
  value is taken for a misprint (the exponent must be -02, not -03, as in the sister example 2-4)
  and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
