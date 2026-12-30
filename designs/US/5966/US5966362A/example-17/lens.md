# Optical disc lens or collimator, 2 elements, 4.297 mm

- lens: US5966362A/example-17
- source: US5966362A
- example: Example 17, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 4.297
- magnification: -0.16667
- numerical_aperture: 0.6
- half_field_deg: not given
- wavelength_um: 0.635
- reading: program

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical system for
recording and reproducing for use in optical information recording medium". It has 2 elements and 4
aspheric surfaces. The focal length is 4.297 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.635 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.923 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1. This is 0.16667 times the 0.6 at the image.
- Field: not given in the lens table.
- Image: surface 6, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.762 | 2 | 1.4981 | element 1, asphere |
| 2 | -12.777 | 3 | air | asphere |
| 3 | 2.304 | 2.6 | 1.4981 | element 2, asphere |
| 4 | -179.922 | 1.57 | air | asphere |
| 5 | infinity | 0.6 | 1.58 |  |
| 6 | infinity |  | air | image, back of the disc |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.4679 | 3.0197E-04 | 0 | 0 | 0 |
| 2 | -0.81073 | 1.5927E-04 | 4.39E-06 | -8.0963E-08 | 0 |
| 3 | -0.82817 | 5.4434E-03 | 4.2699E-04 | 2.8973E-05 | 3.5507E-06 |
| 4 | -22.549 | 7.4197E-03 | -1.4595E-03 | 1.25E-05 | 2.0863E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2969 | mm | 0.0172 | printed | lens table of Example 17 in text.md |
| magnification | magnification | paraxial | -0.16667 |  | 0.00067 | printed | printed with the table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 4 is printed as +1.45950E-03 here, but as -1.45950E-03 in Example 2, which is the
  same objective lens. Only the negative one brings the light together, so it is taken.
- The table is a coupling lens and an objective lens. The printed magnification is -1/6. With the
  printed object distance real rays of the whole aperture meet at the back of the disc within 1
  micrometer.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
