# Disc objective with a diffractive surface, NA 0.55, 780 nm

- lens: US5978140A/embodiment-1
- source: US5978140A
- example: First embodiment, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.003
- numerical_aperture: 0.55
- wavelength_um: 0.78
- reading: AI

## Description

A plastic objective for disc drives, by Asahi Optical (Pentax). The front face carries 19 fine
rings, a diffractive surface on top of the curved one. They keep the focus in place when the color
of the laser drifts. The patent explains how to calculate the shape of the rings.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 780 nm, first order. At another wavelength λ the path is φ λ / 780. A
  negative C2 focuses. The patent gives the terms P2, P4 and so on in wavelengths. Here they are
  multiplied by 0.78 µm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 3.3033.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.988 | 1.72 | 1.53677 | element 1, diffractive, asphere |
| 2 | -6.753 | 1.3 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 | cover layer of the disc |
| 4 | infinity | 0.004743464 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.51 | -5.68E-05 | -1.885E-04 | 6.15E-05 | -6.84E-05 |
| 2 | 0 | 1.651E-02 | -4.481E-03 | 4.893E-04 | -8.8E-06 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -4.15061E-03 | -2.51113E-04 | 1.31258E-05 | 8.41776E-06 | -4.75691E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 3.003 | mm | 0.012 | printed | Table 1, text.md |
| focal_length_diffractive | focal length of the rings alone | -1/(2 C2) | 120.465 | mm | 0.05 | printed | Table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A10 of the rear face is printed as -8.8000E-5. With it the edge of the beam
  misses the focus by 0.05 mm (1 wave of path difference). With -8.8000E-6 all rays meet within
  0.0003 mm. No other single change does that well.
- The rings are printed in two ways, as a thin film of index 781 between two nearly equal curves
  (radius 1.987959 and 1.988) and as a series. Both agree. The series with all five terms is used
  here.
- Indices at 830 nm: lens 1.53560, cover layer 1.57167.
- The width of the beam is not printed; 3.3033 mm is 2 x 3.003 x 0.55.
- The table was read by an AI from the text of the patent and traced before it was taken.
