# Projection lens of a rangefinder, 2 elements, 10.15 mm, f/1.13

- lens: US5341186A/lens-table-2
- source: US5341186A
- example: Lens table 2, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.15
- f_number: 1.13
- half_field_deg: not given
- wavelength_um: 0.9
- reading: program

## Description

A lens that sends out the light of an autofocus rangefinder, by Olympus Optical Co., Ltd. from the
patent "Active autofocusing type rangefinder optical system". It has 2 elements and 2 aspheric
surfaces. The focal length is 10.15 mm at f/1.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 900 nm, the wavelength of the light source.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.183 | 1.9 | 1.48536 | element 1, asphere |
| 2 | -100 | 0.2 | air |  |
| 3 | infinity | 9 | 1.48536 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 100 | 2.34 | 1.48536 | element 2 |
| 6 | -5.665 | 5.623089 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.532 | -1.9713E-04 | -2.1883E-06 | -7.8732E-08 |
| 6 | -0.0672 | 1.601E-03 | -7.711E-06 | 2.297E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.15 | mm | 0.0406 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 5.66 mm to the light source. That is the best focus of the real rays at the full
  aperture; the paraxial focus is at 5.623 mm.
- The table runs from the far object to the light source (IRED), against the light.
