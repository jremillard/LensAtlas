# Bravais lens for a laser printer, 4 elements, magnification 1.46

- lens: US5966252A/table-1
- source: US5966252A
- example: TABLE 1 in text.md
- type: beam expander
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -49.025
- magnification: 1.463
- wavelength_um: 0.5876
- reading: AI

## Description

A beam expander by Eastman Kodak Company from the patent "Bravais lens". It has 4 elements with
spherical surfaces only. The focal length is -49.025 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -39.15 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 1.91.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 16.189 | 3 | 1.487 / 84.5 | 0.955 | FK-51, element 1 |
| 2 | -16.189 | 1.5 | air | 0.875 |  |
| 3 | -13.672 | 2.33 | 1.558 / 54.2 | 0.775 | KZFSN-2, element 2 |
| 4 | 70.462 | 8.254 | air | 0.72 |  |
| 5 | -6.197 | 2 | 1.487 / 84.5 | 0.48 | FK-51, element 3 |
| 6 | 6.197 | 3 | air | 0.495 |  |
| 7 | 16.61 | 4 | 1.558 / 54.2 | 0.635 | KZFSN-2, element 4 |
| 8 | -16.61 | 15.00196 | air | 0.7 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object at -39.15 mm | 1.463 |  | 0.01 | printed | Table 2 in text.md (0.02086 / 0.01426) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: 1.91 mm is the printed diameter of the axial beam at surface 1. By the text it is twice
  the usual (1/e^2) diameter of the laser beam at 685 nm. The semi-diameters are half the printed
  clear apertures.
- A Bravais lens makes an image larger without moving it. The light already converges when it
  arrives: its waist would lie 39.15 mm behind surface 1, and the lens forms the new waist at nearly
  the same place, 1.46 times larger (Table 2: 0.01426 to 0.02086 mm at 532 nm).
- The glasses are Schott FK-51 and KZFSN-2, whose colors make the lens the same for red, green and
  blue lasers (457.9, 532 and 685 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
