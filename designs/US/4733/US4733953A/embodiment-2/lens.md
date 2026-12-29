# Projection television lens, 4 lenses, F/1.08, f = 131.43 mm

- lens: US4733953A/embodiment-2
- source: US4733953A
- example: embodiment 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 131.43
- f_number: 1.08
- half_field_deg: 25.0
- magnification: -0.07
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Matsushita. It throws the picture of a small, very bright
picture tube onto a large screen; a set has three of them, for red, green and blue. Two of the four
lenses are plastic with aspheric surfaces. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2042.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.148 | 24 | 1.49294 / 57 | asphere |
| 2 | -295.628 | 23 | air | asphere |
| 3 | -303.011 | 20 | 1.81264 / 25.3 |  |
| 4 | 955.215 | 46 | air |  |
| 5 | 129.893 | 23.5 | 1.72341 / 50.1 |  |
| 6 | -184.952 | 44 | air |  |
| 7 | -62.901 | 4 | 1.49294 / 57 | asphere |
| 8 | 247.546 | 11.3 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | glass of the tube |
| 10 | -2350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.344481 | -1.51906E-07 | 1.77335E-11 | -9.44829E-15 | -1.31041E-19 |
| 2 | 0 | -3.65923E-08 | 6.05177E-12 | 1.96865E-15 | -9.35704E-19 |
| 7 | -0.82744 | -2.34074E-06 | 8.17269E-10 | -1.45157E-13 | 1.50963E-17 |
| 8 | 0 | -1.35724E-06 | 4.21621E-10 | -6.44595E-14 | 3.93434E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131.43 | mm | 0.526 | printed | embodiment 2 in text.md |
| magnification | magnification |  | -0.07 |  | 0.00028 | printed | embodiment 2 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 1.85 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the tube glass is missing in the text. The one of the first embodiment is used.
- The exponent of the last asphere term of surface 8 stands behind the table in the text ("x
  10^-18"). The rays then meet within about 1 mm.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 1.4 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
