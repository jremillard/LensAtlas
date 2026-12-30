# Optical disc lens or collimator, 2 elements, 11.429 mm

- lens: US5966362A/example-15
- source: US5966362A
- example: Example 15, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 11.429
- magnification: -0.33333
- numerical_aperture: 0.6
- half_field_deg: not given
- wavelength_um: 0.635
- reading: program

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical system for
recording and reproducing for use in optical information recording medium". It has 2 elements and 4
aspheric surfaces. The focal length is 11.429 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.635 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12.075 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.2. This is 0.33333 times the 0.6 at the image.
- Field: not given in the lens table.
- Image: surface 6, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.965 | 2 | 1.4981 | element 1, asphere |
| 2 | -7.055 | 10 | air | asphere |
| 3 | 2.165 | 2.6 | 1.4981 | element 2, asphere |
| 4 | -8.48 | 1.57 | air | asphere |
| 5 | infinity | 0.6 | 1.58 |  |
| 6 | infinity |  | air | image, back of the disc |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.1687 | -1.164E-04 | 0 | 0 | 0 |
| 2 | -0.70223 | 6.3933E-05 | -8.9553E-07 | -1.374E-08 | 0 |
| 3 | -0.83677 | 5.0721E-03 | 3.249E-04 | 2.1134E-05 | -3.966E-06 |
| 4 | -22.549 | 1.2798E-02 | -5.0484E-03 | 1.0383E-03 | -9.0999E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.429 | mm | 0.0457 | printed | lens table of Example 15 in text.md |
| magnification | magnification | paraxial | -0.33333 |  | 0.0013 | printed | printed with the table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is a coupling lens and an objective lens. The printed magnification is -1/3. With the
  printed object distance real rays of the whole aperture meet at the back of the disc within 0.5
  micrometer.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
