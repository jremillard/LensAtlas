# Projection television lens of three lenses for a curved tube, 137 mm F/1.0

- lens: US4595263A/table-1
- source: US4595263A
- example: Table I, FIG. 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 137.0
- f_number: 1.0
- half_field_deg: 26.0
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

- Object at a distance of 1160 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image: surface 8, sphere with the radius -133.33.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.89 | 33 | 1.490 |  |
| 2 | 2390 | 34.15 | air | asphere |
| 3 | infinity | 8.5 | 1.490 |  |
| 4 | -939.82 | 46.32 | air | asphere |
| 5 | 200.31 | 29.96 | 1.490 | asphere |
| 6 | -129.73 | 47.75 | air |  |
| 7 | -133.33 | 15 | 1.520 | face plate of the tube |
| 8 | -133.33 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 8.87E-08 | -1.131E-11 | 2.566E-16 | 0 |
| 4 | 0 | 2.88E-07 | 4.906E-11 | -4.938E-15 | 3.06E-18 |
| 5 | 0 | -8.359E-08 | 1.48E-11 | -1.753E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 137 | mm | 0.548 | printed | table header |
| magnification | magnification | screen at the printed throw | -0.12107 |  | 0.003 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification as 8.26, from the tube to the screen. Here the light comes
  from the screen.
- The object is the screen. Its distance is the printed throw. The patent does not say from where it
  is measured; surface 1 is taken.
- Focal length: the printed value counts the curved picture surface (surface 8) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 129.04 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
