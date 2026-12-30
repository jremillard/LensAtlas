# Optical disc lens, 3 elements, 1 mm

- lens: US4741606A/embodiment-3
- source: US4741606A
- example: Embodiment 3, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1
- numerical_aperture: 0.55
- half_field_deg: not given
- magnification: -0.37
- wavelength_um: 0.87
- reading: program

## Description

An optical disc lens by Minolta Camera Kabushiki Kaisha from the patent "Objective lens system for
optical recording and reading device". It has 3 elements and one aspheric surface. The focal length
is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.87 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.56854 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.1. The patent prints the
  numerical aperture, 0.55, and no F-number.
- Field: not given in the lens table.
- Image plane: the rear face of the cover glass, the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.341 | 1.78866 | element 1, asphere |
| 2 | -1.566 | 0.716 | air |  |
| 3 | infinity | 0.341 | 1.70433 | element 2 |
| 4 | -1.658 | 0.114 | air |  |
| 5 | 1.271 | 0.341 | 1.78866 | element 3 |
| 6 | 13.703 | 0.455 | air |  |
| 7 | infinity | 0.273 | 1.56923 | cover glass |
| 8 | infinity | 0 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.8466E-01 | -3.5226E-03 | -1.2227E-01 | -2.7499E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0 | mm | 0.004 | printed | lens table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.37, like the distance of the image.
