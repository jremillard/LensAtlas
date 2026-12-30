# Projection television lens of two lenses for a curved tube, 168.32 mm F/1.0

- lens: US4573769A/table-3
- source: US4573769A
- example: Table III, FIG. 7, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 168.32
- f_number: 1.0
- half_field_deg: 22.5
- wavelength_um: 0.525
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set from behind,
by Philips. It has only two lenses of plastic, each with one asphere. The front glass of the tube is
curved, so no field lens is needed. A mirror fits into the space between the two lenses and folds
the light by 90 degrees. The table is drawn straight.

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
- Half field: 22.5 degrees.
- Image: surface 6, sphere with the radius -178.57.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.48 | 21.28 | 1.5727 |  |
| 2 | 1386.46 | 136.64 | air | asphere |
| 3 | 108.18 | 32.48 | 1.5727 |  |
| 4 | -1036.7 | 75.25 | air | asphere |
| 5 | -158.73 | 15 | 1.5200 | face plate of the tube |
| 6 | -178.57 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1 | 3.477E-08 | -4.888E-14 | 4.453E-18 |
| 4 | -1 | 9.328E-08 | -5.375E-12 | 3.432E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 168.32 | mm | 0.673 | printed | table of the element values |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification as 9, from the tube to the screen. The table gives 8.0 for the
  printed throw.
- The object is the screen. Its distance is the printed throw. The patent does not say from where it
  is measured; surface 1 is taken.
- Focal length: the printed value counts the curved picture surface (surface 6) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 157.80 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Focal length: the heading of the table prints 16.835 cm, the table of the element values 168.32
  mm. The second one follows from the table.
