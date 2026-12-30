# Projection television lens of three lenses for a curved tube, 89.3 mm F/1.0

- lens: US4595263A/table-3
- source: US4595263A
- example: Table III, FIG. 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.3
- f_number: 1.0
- half_field_deg: 37.2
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

- Object at a distance of 750 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image: surface 8, sphere with the radius -104.25.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.08 | 22.73 | 1.5727 |  |
| 2 | 239.47 | 11.59 | air | asphere |
| 3 | 1008.37 | 5.07 | 1.5727 |  |
| 4 | 546.09 | 23.01 | air | asphere |
| 5 | 179.01 | 28.7 | 1.5727 | asphere |
| 6 | -85.69 | 41.74 | air |  |
| 7 | -104.52 | 12 | 1.520 | face plate of the tube |
| 8 | -104.25 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.521E-08 | -2.2E-10 | 4.278E-14 | 5.72E-18 |
| 4 | 0 | 1.338E-06 | 4.718E-10 | 1.058E-13 | 1.786E-18 |
| 5 | 0 | -2.446E-07 | 9.434E-11 | -1.444E-14 | -4.9E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 89.3 | mm | 0.357 | printed | table header |
| magnification | magnification | screen at the printed throw | -0.125 |  | 0.003 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification as 8, from the tube to the screen. Here the light comes from
  the screen.
- The object is the screen. Its distance is the printed throw. The patent does not say from where it
  is measured; surface 1 is taken.
- Focal length: the printed value counts the curved picture surface (surface 8) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 84.80 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
