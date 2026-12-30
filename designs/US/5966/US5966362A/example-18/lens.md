# Optical disc lens or collimator, 2 elements, 3.734 mm

- lens: US5966362A/example-18
- source: US5966362A
- example: Example 18, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.734
- magnification: -0.16667
- numerical_aperture: 0.6
- half_field_deg: not given
- wavelength_um: 0.635
- reading: program

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical system for
recording and reproducing for use in optical information recording medium". It has 2 elements and 4
aspheric surfaces. The focal length is 3.734 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.635 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.342 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1. This is 0.16667 times the 0.6 at the image.
- Field: not given in the lens table.
- Image: surface 6, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.844 | 2 | 1.4981 | element 1, asphere |
| 2 | -11.754 | 3 | air | asphere |
| 3 | 2.13 | 2.6 | 1.4981 | element 2, asphere |
| 4 | -8.053 | 1.57 | air | asphere |
| 5 | infinity | 0.6 | 1.58 |  |
| 6 | infinity |  | air | image, back of the disc |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.5249 | -1.6911E-05 | 0 | 0 | 0 |
| 2 | -0.90204 | 1.6006E-05 | -8.6971E-08 | -1.7393E-10 | 0 |
| 3 | -0.50617 | 8.7233E-04 | 8.861E-05 | 7.5084E-06 | -1.2282E-06 |
| 4 | -22.551 | 1.3184E-02 | -3.629E-03 | 6.2866E-04 | -4.9979E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.734 | mm | 0.0149 | printed | lens table of Example 18 in text.md |
| magnification | magnification | paraxial | -0.16667 |  | 0.00067 | printed | printed with the table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is a coupling lens and an objective lens. The printed magnification is -1/6. With the
  printed object distance real rays of the whole aperture meet at the back of the disc within 0.5
  micrometer.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
