# Optical disc lens or collimator, 4 elements, 1.765 mm

- lens: US6788473B2/design-example-2
- source: US6788473B2
- example: Optical design example 2 (Table 3) in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- wavelength_um: 0.405
- reading: AI

## Description

An optical disc lens or collimator by Samsung Electronics Co., Ltd. from the patent "Objective lens
device for correcting chromatic aberration and optical pickup employing the same". It has 4 elements
and 1 aspheric surface. The focal length is 1.765 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.0. It is printed.
- Field: not given in the text.
- Image plane: surface 7, the rear face of the cover layer.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.823244 | 1.35 | 1.646734 / 47.1 | element 1 |
| 2 | -2.798572 | 0.5 | 1.806295 / 27.5 | element 2 |
| 3 | 148.526158 | 1.020972 | air |  |
| 4 | 0.903599 | 1.3 | 1.605183 / 61.3 | element 3, asphere |
| 5 | infinity | 0.15 | air |  |
| 6 | infinity | 0.1 | 1.621462 / 31 | cover layer of the disc, element 4 |
| 7 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.59643 | 8.0758E-02 | -8.27319E-03 | 1.65423E-01 | -9.12224E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | Optical design example 2 (Table 3) in text.md |
| f23 | focal length of the second lens, in air | surfaces 2 to 3 | -3.402 | mm | 0.002 | printed | text below Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Glasses as printed: lens 1 E-BaF8 (HOYA), lens 2 E-FD4 (HOYA), lens 3 M-BaCD5N (HOYA). Indices are
  for 405 nm, Abbe numbers for the d line.
- Real rays over the full pupil meet the axis within 0.0012 mm of the paraxial focus, which lies
  less than 0.001 mm behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
