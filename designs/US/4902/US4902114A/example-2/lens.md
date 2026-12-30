# Laser disc lens for a near source, 1 element, NA 0.45, 1 : 3.3

- lens: US4902114A/example-2
- source: US4902114A
- example: Example 2
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- magnification: -1/3.3
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic lens for an optical disc player, by Konica, with two aspheric surfaces. It takes
the light straight from the laser, without a collimator, and focuses it through the protective layer
of the disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a wavelength. The Abbe number is for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at a distance of 3.99794 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1364.
- Field: not given in the text.
- Image plane: the back of the cover glass. The last thickness is what is left to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.21751 | 0.8696 | 1.48595 / 55 | element 1, asphere |
| 2 | -0.94165 | 0.6279 | air | asphere |
| 3 | infinity | 0.4174 | 1.55000 / 55 | disc |
| 4 | infinity | 7.3941e-05 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 1.1 | 3.02717E-01 | -1.53156E-01 | -7.29564E-02 | -3.56817E-01 |
| 2 | -0.9 | 0 | 6.81226E-01 | -1.27389E+00 | 1.22104E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of example 2 |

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
- The conic constant of surface 2 is printed -0.09000. It is read as -0.90000: with it the light
  comes to a point within 0.01 wavelengths, with the printed one within 3 wavelengths, at a focal
  length of 1 mm. The other terms agree as printed.
- The table calls the first term behind A_2 of surface 1 A_3. It is A_4: the lens is sharp with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
