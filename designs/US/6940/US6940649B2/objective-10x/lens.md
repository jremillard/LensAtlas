# Plastic microscope objective, 10x, NA 0.15

- lens: US6940649B2/objective-10x
- source: US6940649B2
- example: Microscope objective, in text.md
- type: microscope objective
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- magnification: -10
- numerical_aperture: 0.15
- wavelength_um: 0.55
- reading: AI

## Description

A low-cost microscope objective of one thick plastic lens and a thin plastic plate, by the
University of Colorado. It forms the picture straight on a chip. With a wavy extra surface and a
computer the depth of focus grows a lot.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.45906 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.973107 | 1.415926 | 1.4934 | acrylic, asphere |
| 2 | -2.882275 | 0.7648311 | air | asphere |
| 3 | infinity | 0.1 | 1.4934 | acrylic, thin plate with an aspheric face |
| 4 | infinity | 25.83517 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.680295 | 1.3191E-02 | -2.2886E-01 | 1.39609E-01 | -2.50285E-01 | -1.8807E-01 | 1.93763E-01 |
| 2 | -1.029351 | -8.797E-03 | 1.7236E-02 | 7.808E-03 | -2.23224E-01 | 1.60689E-01 | -2.74339E-01 |
| 3 | 0 | -1.8549E-02 | -1.0249E-02 | -3.03999E-01 | 1.369745E+00 | 1.1245778E+01 | -5.97839958E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -10 |  | 0.3 | printed | text, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent adds a wavy cubic surface that blurs the picture evenly, and a computer sharpens it
  again. That extra surface is left out here; this is the lens without it.
- The magnification is -10.17 in the trace.
- The paraxial image lies 27.9 mm behind the last surface, the picture plane at 25.8 mm. The strong
  aspheric terms move the rays at the edge of the aperture, so the best focus differs from the
  paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
