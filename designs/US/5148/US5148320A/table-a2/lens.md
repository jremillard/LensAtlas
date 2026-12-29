# Projection lens for a television tube, 84.1 mm, F/1.12

- lens: US5148320A/table-a2
- source: US5148320A
- example: Table A2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.0735
- f_number: 1.12
- wavelength_um: 0.543
- reading: AI

## Description

A lens for projection television, by Mitsubishi. It throws the picture of a bright one-color tube on
a screen. Six groups: a weak front lens, an aspheric plastic lens, a negative lens against color
errors, the strong glass lens, a second aspheric plastic lens, and a negative lens that closes the
cooling liquid in front of the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 543 nm, the green light of the tube. The Abbe numbers are the usual ones of
  the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 881.53 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.613 | 9.33 | 1.591617 / 61.3 |  |
| 2 | 219.104 | 3.318 | air |  |
| 3 | 100.907 | 6.724 | 1.494250 / 56.9 | asphere |
| 4 | 175.93 | 10.086 | air | asphere |
| 5 | 323.343 | 3.824 | 1.624421 / 36.3 |  |
| 6 | 87.142 | 8.941 | air |  |
| 7 | 79.708 | 23.436 | 1.591617 / 61.3 |  |
| 8 | -102.167 | 21.583 | air |  |
| 9 | -126.946 | 6.76 | 1.494250 / 56.9 | asphere |
| 10 | -66.939 | 22.366 | air | asphere |
| 11 | -40.95 | 4.5 | 1.624428 / 36.3 |  |
| 12 | -44.812 | 6.9 | 1.401958 | cooling liquid |
| 13 | infinity | 14.1 | 1.539800 | front plate of the tube |
| 14 | -350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.953394 | -3.82026E-07 | -1.48962E-10 | 7.5579E-14 | -5.77405E-17 |
| 4 | 8.901923 | 1.04536E-07 | 2.61994E-11 | 1.05877E-13 | -5.11341E-17 |
| 9 | -0.858181 | -8.3166E-07 | 6.86964E-10 | -1.08258E-12 | 3.06723E-16 |
| 10 | -0.800814 | 2.07232E-07 | -3.67751E-10 | -1.45231E-13 | -8.9124E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.0735 | mm | 1.01 | printed | Table A2 |
| magnification | magnification, image on the tube | object at the distance above | -0.106 |  | 0.001 | printed | Table A2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- The focal length comes out 1 % longer than printed, reason unknown. The magnification at the
  printed value puts the image on the tube face within 0.6 mm, and the light of the full aperture
  meets within 0.1 mm of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
