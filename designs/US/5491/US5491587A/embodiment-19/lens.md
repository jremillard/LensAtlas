# Optical disc lens or collimator, 3 elements, 6 mm

- lens: US5491587A/embodiment-19
- source: US5491587A
- example: Embodiment 19, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- numerical_aperture: 0.4
- half_field_deg: 1.0
- wavelength_um: 0.78
- reading: program

## Description

An optical disc lens or collimator by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent
"Collimating lens for optical system using semiconductor laser". It has 3 elements and 2 aspheric
surfaces. The focal length is 6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.8. The patent prints the
  numerical aperture, 0.4, and no F-number.
- Half field: 1.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.73166 | SFS53 |
| 2 | 3.5 | 2 | 1.73145 | LaK011 |
| 3 | infinity | 0.1 | air |  |
| 4 | 3.724 | 3.5 | 1.72359 | LaF8, asphere |
| 5 | 15.895 | 3.633111 | air | asphere, to the image |

The material column is the index at 780 nm. The remarks have the names of the glasses from the
table.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.027 | -4.927E-04 | -2.263E-05 | -1.166E-06 | 1.245E-07 |
| 5 | 0 | 3.254E-03 | -4.674E-05 | 7.5947E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Embodiment 19 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.63 | mm | 0.0145 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: A10 of surface 4 is printed as 0.1245 x 10^-5. With 10^-6 all rays up to NA 0.4 meet
  within 0.0004 mm, as in the other embodiments; as printed they miss the focus by 0.11 mm.
