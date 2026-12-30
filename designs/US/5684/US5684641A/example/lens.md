# Objective lens of a compact disc player with a slight twist, 1 element, NA 0.45

- lens: US5684641A/example
- source: US5684641A
- example: Numerical embodiment
- type: laser lens
- elements: 2
- surfaces: even asphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.3141
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic lens with two aspheric faces that focuses laser light through the disc. Its first
face also gets a very weak saddle shape on purpose. This little astigmatism on the axis makes up for
the one that appears when the lens moves sideways to follow the track. From the patent "Objective
lens and optical head apparatus using the objective lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: the sum of the coefficients times x^i y^j is added to the asphere of the surface.

## System

- Object at a distance of 21.2043 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 3.39.
- Field: object heights up to 0.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.35 | 2.75 | 1.51974 | objective lens, asphere |
| 2 | -3.8689 | 1.813 | air | asphere |
| 3 | infinity | 1.2 | 1.571 | disc |
| 4 | infinity | 0 | air |  |

Materials are the refractive index. No Abbe number is printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.300555 | -5.00518E-03 | -4.59093E-04 | -3.87734E-05 | -1.17422E-05 |
| 2 | -6.59668 | 5.2711E-03 | -1.61964E-03 | 1.3322E-04 | 2.08278E-06 |

| term | surface 1 |
|---|---|
| x^2 y^0 | 1.4678282E-04 |
| x^0 y^2 | -1.4678282E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3141 | mm | 0.0133 | printed | list of numerical values |
| m | magnification |  | -0.1778 |  | 0.001 | printed | list of numerical values |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the distance from the light source to the lens is printed as s = 23.2043.
  With 21.2043 the magnification is -0.1773 (printed -0.1778) and the image lies 0.002 mm from the
  back of the disc. With the printed distance the magnification is -0.160 and the image 0.058 mm
  away.
- The term C5 R² cos(2θ) with C5 = 1.4678282 x 10^-4 of surface 1 is written as C5 (x² - y²) in the
  table of the XY terms. It is so weak that the focal length changes by 0.1 % only. The text does
  not say to which side the angle θ is counted.
- The numerical aperture at the disc is printed as 0.45. The entrance pupil diameter follows from it
  by tracing the rays from the light source.
- The working distance of 1.813 mm and the disc of 1.2 mm are printed.
- The object is the light source, up to 0.7 mm beside the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
