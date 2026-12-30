# Optical disc lens or collimator, 4 elements, 3.333 mm

- lens: US5757758A/example-1
- source: US5757758A
- example: Example 1 in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.333
- magnification: -0.12259
- wavelength_um: 0.635
- reading: AI

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical pickup apparatus
objective lens and converging optical system for optical pickup and optical disk apparatus". It has
4 elements and 2 aspheric surfaces. The focal length is 3.333 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635000 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.55 from surface 1.
- Stop: surface 5, diameter 3.99, as printed.
- Aperture: 3.99 mm diameter at the stop.
- Field: not given in the text.
- Image plane: surface 9, the rear face of the disk substrate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.514546 | element 1 |
| 2 | infinity | 23.9 | air |  |
| 3 | -156 | 1.2 | 1.878333 | element 2 |
| 4 | -20.58 | 2.9 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 2.0282 | 2.6 | 1.4981 | element 3, asphere |
| 7 | -5.223 | 1.526 | air | asphere |
| 8 | infinity | 0.6 | 1.58 | element 4 |
| 9 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.54772 | 5.0718E-04 | 3.256E-05 | -6.0919E-06 | -1.6366E-06 |
| 7 | -21.8737 | 9.8897E-03 | -2.9123E-03 | 5.7052E-04 | -5.0245E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the disk | light through the edge of the stop, real ray | 0.6 |  | 0.004 | printed | text below the table of Example 1, NA1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table begins with the laser, 0.55 mm in front of the window (surface 1). Surfaces 1 and 2 are
  the hologram beam splitter, surfaces 3 and 4 the collimator lens, surfaces 6 and 7 the objective
  lens and surfaces 8 and 9 the disk substrate.
- The magnification is calculated, not printed.
- The sharpness on the axis was checked with real rays; the image lies on the rear face of the
  substrate.
- The table was read by an AI from the text of the patent and traced before it was taken.
