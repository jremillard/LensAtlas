# Projection television lens of two lenses for a curved tube, 128.21 mm F/0.94

- lens: US4573769A/table-2
- source: US4573769A
- example: Table II, FIG. 4, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 128.21
- f_number: 0.94
- half_field_deg: 25.7
- wavelength_um: 0.525
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set from behind,
by Philips. It has only two lenses of plastic, each with one asphere. The front glass of the tube is
curved, so no field lens is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 525 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent has centimeters and the conic constant ε = 1 + K. Both are converted.

## System

- Object at a distance of 1190 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7 degrees.
- Image: surface 6, sphere with the radius -150.16.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.53 | 25 | 1.5756 |  |
| 2 | 459.96 | 87.04 | air | asphere |
| 3 | 88.39 | 29.11 | 1.5756 |  |
| 4 | -880.28 | 56.87 | air | asphere |
| 5 | -136.99 | 12 | 1.5200 | face plate of the tube |
| 6 | -150.16 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 1.021E-07 | 3.952E-13 | 3.938E-17 | 8.644E-21 |
| 4 | -1 | 2.4E-07 | -1.089E-11 | -2.332E-15 | 3.722E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 128.21 | mm | 0.513 | printed | table of the element values |
| magnification | magnification | screen at the printed throw | -0.1111 |  | 0.001 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification as 9, from the tube to the screen. The table gives 9.0 for the
  printed throw.
- The object is the screen. Its distance is the printed throw. The patent does not say from where it
  is measured; surface 1 is taken.
- Focal length: the printed value counts the curved picture surface (surface 6) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 121.81 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
