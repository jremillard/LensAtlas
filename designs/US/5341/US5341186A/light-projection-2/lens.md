# Projection lens of a rangefinder, 1 elements, 10 mm, f/1.11

- lens: US5341186A/light-projection-2
- source: US5341186A
- example: Example 2 [Light Projection System], in text.md
- type: projection lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.11
- half_field_deg: not given
- wavelength_um: 0.9
- reading: AI

## Description

A lens that sends out the light of an autofocus rangefinder, by Olympus Optical Co., Ltd. from the
patent "Active autofocusing type rangefinder optical system". It has 1 elements and 2 aspheric
surfaces. The focal length is 10 mm at f/1.11.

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
| 1 | 7.813 | 11.42 | 1.48536 | asphere |
| 2 | -6.694 | 5.223909 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.061 | -1.457E-04 | 0 | 0 |
| 2 | 0 | 5.622E-04 | 9.984E-05 | -4.352E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | lens table of Example 2 [Light Projection System] in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The table runs from the far object to the light source (IRED), against the light.
