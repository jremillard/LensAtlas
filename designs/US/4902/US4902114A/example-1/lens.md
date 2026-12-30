# Laser disc lens for a near source, 1 element, NA 0.45, 1 : 5

- lens: US4902114A/example-1
- source: US4902114A
- example: Example 1
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- magnification: -1/5
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic lens for an optical disc player, by Konica, with two aspheric surfaces. It takes
the light straight from the laser, without a collimator, and focuses it through the protective layer
of the disc. The plate in front stands for the window of the laser and a beam splitter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a wavelength. The Abbe number is for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at a distance of 5.7042 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: not given in the text.
- Image plane: the back of the cover glass. The last thickness is what is left to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.075 | 1.49000 / 55 | laser window and beam splitter |
| 2 | infinity | 0 | air |  |
| 3 | 2.49988 | 0.8 | 1.48535 / 55 | element 1, asphere |
| 4 | -1.0647 | 0.6205 | air | asphere |
| 5 | infinity | 0.3 | 1.57000 / 30 | disc |
| 6 | infinity | -1.16454e-05 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 3 | 2 | 5.42965E-01 | 4.80174E-02 | -9.475E-02 | 0 |
| 4 | -8.8355 | 0 | -6.99783E-02 | 1.21784E-01 | -1.03309E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It is calculated for the printed magnification. The focus then falls
  on the back of the disc layer to 0.0001 of the focal length, which confirms the table.
- Aperture: the patent prints NA 0.45, on the side of the disc. On the side of the source it is
  smaller by the magnification.
- Wavelength: not named with the tables. 0.78 µm, usual for these lasers, is used for the path
  difference only.
- A_2, the term with r², adds to the curvature at the vertex.
- The patent gives no distance between the plate and the lens but 0. It has no influence on the
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
