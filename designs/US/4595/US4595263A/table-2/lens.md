# Projection television lens of three lenses for a curved tube, 142 mm F/0.95

- lens: US4595263A/table-2
- source: US4595263A
- example: Table II, FIG. 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 142.0
- f_number: 0.95
- half_field_deg: 22.6
- wavelength_um: 0.525
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set from behind,
by Philips. It has three plastic lenses, each with one asphere. The front glass of the tube is
curved, so no field lens is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 525 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent has centimeters and the conic constant ε = 1 + K. Both are converted.

## System

- Object at a distance of 1370 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image: surface 8, sphere with the radius -167.7.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.33 | 42.8 | 1.5727 |  |
| 2 | 1151.1 | 17.23 | air | asphere |
| 3 | infinity | 5 | 1.5727 |  |
| 4 | 318.7 | 43.16 | air | asphere |
| 5 | 223.69 | 40.12 | 1.5727 | asphere |
| 6 | -139.23 | 64.28 | air |  |
| 7 | -156.25 | 12 | 1.520 | face plate of the tube |
| 8 | -167.7 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.958E-08 | -6.202E-12 | 7.273E-16 | 8.549E-20 |
| 4 | 0 | 4.186E-07 | 3.424E-11 | 6.976E-15 | 2.836E-19 |
| 5 | 0 | -3.47E-08 | -7.809E-12 | 2.47E-15 | -3.791E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 142 | mm | 0.568 | printed | table header |
| magnification | magnification | screen at the printed throw | -0.10811 |  | 0.003 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification as 9.25, from the tube to the screen. Here the light comes
  from the screen.
- The object is the screen. Its distance is the printed throw. The patent does not say from where it
  is measured; surface 1 is taken.
- Focal length: the printed value counts the curved picture surface (surface 8) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 135.50 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
