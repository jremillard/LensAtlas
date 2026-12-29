# Optical disc lens or collimator, 3 elements, 3.31 mm, NA 0.55

- lens: US5173809A/example-8
- source: US5173809A
- example: Example 8, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- numerical_aperture: 0.55
- half_field_deg: 1.7
- wavelength_um: 0.78
- reading: program

## Description

An optical disc lens or collimator by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective
lens system of optical information recording/reproducing apparatus". It has 3 elements and 2
aspheric surfaces. The focal length is 3.31 mm, with a half field of 1.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.641. The patent prints the
  numerical aperture, 0.55, and no F-number.
- Half field: 1.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.82484 | element 1 |
| 2 | 3 | 1.5 | 1.82195 | element 2 |
| 3 | infinity | 0.2 | air |  |
| 4 | 2.005 | 2.08 | 1.48479 | element 3, asphere |
| 5 | -5.231 | 1.4 | air | asphere |
| 6 | infinity | 1.2 | 1.5112 | cover glass of the disc |
| 7 | infinity | -0.001659715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.5223 | -1.4E-04 | -4.966E-05 | 1.654E-05 | -1.292E-05 |
| 5 | -3.168 | 1.74E-02 | -4.011E-03 | 5.593E-04 | -3.494E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The distance to the disc, 1.4, is printed (wd). The patent says that the disc has a cover glass of
  BK7, but not how thick it is. 1.2 mm, the usual thickness, is taken; it puts the image on the back
  of the glass. The index 1.5112 of BK7 at 780 nm is from the glass catalog.
- The aspheric terms of example 8 are not printed. Its last lens is that of example 7, so the terms
  of Table 15 are taken.
