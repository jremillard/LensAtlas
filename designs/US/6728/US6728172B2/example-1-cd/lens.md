# Objective for DVD and CD, CD, 3.07 mm, NA 0.45

- lens: US6728172B2/example-1-cd
- source: US6728172B2
- example: The example with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.07
- magnification: -0.0609756098
- numerical_aperture: 0.45
- wavelength_um: 0.785
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. Here with the CD: cover layer 1.2 mm, light of 785
nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 53.364 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.02744.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8936 | 1.72 | 1.5254 | objective, asphere |
| 2 | -7.4933 | 1.53 | air | asphere |
| 3 | infinity | 1.2 | 1.5706 | cover layer of the disc |
| 4 | infinity | 0.0026912 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.6813 | 2.2355E-02 | -6.6092E-04 | -8.2995E-05 | 1.458E-04 | -3.3081E-05 | -2.0662E-07 |
| 2 | 4.4788 | 2.263E-02 | -1.0134E-02 | 5.7698E-03 | -2.4327E-03 | 5.3029E-04 | -4.6673E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | table in text.md |
| magnification | magnification |  | -0.0609756098 | 1 | 0.000244 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.499 mm from the
  axis. The outer one, only for the DVD: radius 2.0428, K -0.30932, A0 0.013725, A4 0.015836, A6
  -0.0074303, A8 0.0013378, A10 -0.00020358, A12 2.1216e-06, A14 -5.2143e-06; light path of the
  rings in mm at 655 nm: C2 0.0036039, C4 -0.0022324, C6 0.00063457, C8 -0.00022513, C10 1.9017e-05.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.45, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.002 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
