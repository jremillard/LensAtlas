# Objective for optical discs, one lens, 0.131 mm, NA 0.83, 660 nm

- lens: US6512640B2/example-5
- source: US6512640B2
- example: Example 5 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.131
- magnification: -0.1456
- numerical_aperture: 0.83
- wavelength_um: 0.66
- reading: AI

## Description

A tiny objective by Konica for a flying optical head: one lens with two aspheric faces, focal length
0.131 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 660 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.94 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1208.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.115 | 0.226 | 1.79998 / 40.9 | objective, asphere |
| 2 | -0.147 | 0.0355971 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3946 | -7.8479E+00 | -2.3519E+03 | 5.6266E+04 | -2.74E+06 | -2.0657E+08 | 7.5407E+06 | -3.5744E+10 |
| 2 | -77.181 | 2.4008E+01 | -1.0585E+04 | 9.3242E+05 | 0 | -1.0004E+09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.131 | mm | 0.000524 | printed | table in text.md |
| magnification | magnification |  | -0.1456 | 1 | 0.000582 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification -0.1456 but not the object distance and the image distance.
  The object distance, 0.94 mm, is calculated from the magnification.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.83, times the
  magnification.
- Check: the wave error on the axis is 0.008 waves (rms) at the best focus; the patent prints 0.003.
- The table was read by an AI from the text of the patent and traced before it was taken.
